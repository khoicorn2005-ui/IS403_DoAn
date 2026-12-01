import os, json, time, hashlib
import numpy as np
import pandas as pd
from scipy.stats import norm

UTILS_VERSION = '11-11-2026-v2'
SEED = 42

# 1. Cac moc thoi gian chia Fold mo rong (C1-C5) va Tap Test chinh thuc (D6-D8)
FOLDS = [
    ('2013-01-01', '2016-07-31', '2016-08-01', '2016-11-30'),  # Fold 1
    ('2013-01-01', '2016-11-30', '2016-12-01', '2017-03-31'),  # Fold 2
    ('2013-01-01', '2017-03-31', '2017-04-01', '2017-07-31'),  # Fold 3
]
FINAL = ('2013-01-01', '2017-07-31', '2017-08-01', '2017-12-31')

def split_masks(df, tr_start, tr_end, va_start, va_end):
    d = pd.to_datetime(df['date'])
    tr = (d >= tr_start) & (d <= tr_end)
    va = (d >= va_start) & (d <= va_end)
    return tr.to_numpy(), va.to_numpy()

def early_stop_split(df, train_mask, val_ratio=0.20):
    d = pd.to_datetime(df.loc[train_mask, 'date'])
    uniq_dates = np.sort(d.unique())
    n_learn = int(np.floor(len(uniq_dates) * (1.0 - val_ratio)))
    last_learn_date = pd.Timestamp(uniq_dates[n_learn - 1])
    all_dates = pd.to_datetime(df['date'])
    learn_mask = train_mask & (all_dates <= last_learn_date).to_numpy()
    stop_mask  = train_mask & (all_dates >  last_learn_date).to_numpy()
    return learn_mask, stop_mask, last_learn_date

# 2. Tao dac trung nen chong ro ri (dung .shift(1) cho rolling/ewm)
def add_features(df):
    out = df.sort_values(['store', 'item', 'date']).reset_index(drop=True).copy()
    d = pd.to_datetime(out['date'])
    out['year'] = d.dt.year; out['month'] = d.dt.month; out['day'] = d.dt.day
    out['week'] = d.dt.isocalendar().week.astype(int)
    out['dayofweek'] = d.dt.dayofweek; out['quarter'] = d.dt.quarter
    out['dayofyear'] = d.dt.dayofyear
    out['is_month_start'] = d.dt.is_month_start.astype(int)
    out['is_month_end']   = d.dt.is_month_end.astype(int)
    out['is_quarter_start'] = d.dt.is_quarter_start.astype(int)
    out['is_quarter_end']   = d.dt.is_quarter_end.astype(int)
    out['is_year_start'] = d.dt.is_year_start.astype(int)
    out['is_year_end']   = d.dt.is_year_end.astype(int)
    for col, P in [('month', 12.0), ('dayofweek', 7.0), ('dayofyear', 365.25)]:
        out[f'{col}_sin'] = np.sin(2 * np.pi * out[col] / P)
        out[f'{col}_cos'] = np.cos(2 * np.pi * out[col] / P)
    g = out.groupby(['store', 'item'])['sales']
    for k in [1, 7, 14, 21, 28]:
        out[f'lag_{k}'] = g.shift(k).fillna(0.0)
    s1 = g.shift(1)
    for w in [7, 14, 30]:
        r = s1.groupby([out['store'], out['item']]).rolling(w, min_periods=1)
        out[f'mean_{w}'] = r.mean().reset_index(level=[0,1], drop=True).fillna(0.0)
        out[f'std_{w}']  = r.std(ddof=1).reset_index(level=[0,1], drop=True).fillna(0.0)
    for span in [7, 30]:
        out[f'ewm_{span}'] = s1.groupby([out['store'], out['item']]).transform(
            lambda x: x.ewm(span=span, adjust=False).mean()).fillna(0.0)
    return out

def leak_test(df):
    sub = df[(df['store']==1) & (df['item']==1)].copy().reset_index(drop=True)
    f1 = add_features(sub)
    sub2 = sub.copy(); sub2.loc[100, 'sales'] = 9999
    f2 = add_features(sub2)
    check_cols = [c for c in f1.columns if c not in ('date', 'sales')]
    same_t = np.allclose(f1.loc[100, check_cols].to_numpy(float), f2.loc[100, check_cols].to_numpy(float))
    diff_next = not np.allclose(f1.loc[101, check_cols].to_numpy(float), f2.loc[101, check_cols].to_numpy(float))
    return bool(same_t), bool(diff_next)

# 3. Ham cua so 3D cho 4 mang hoc sau
def make_padded(df, feature_cols, T=29):
    df_sorted = df.sort_values(['store', 'item', 'date']).reset_index(drop=True)
    arr_list, pos_list = [], []
    offset = 0
    for _, grp in df_sorted.groupby(['store', 'item'], sort=False):
        vals = grp[feature_cols].to_numpy(np.float32)
        pad = np.zeros((T, vals.shape[1]), dtype=np.float32)
        padded = np.vstack([pad, vals])
        arr_list.append(padded)
        n = len(vals)
        pos_list.append(np.arange(offset + T, offset + T + n, dtype=np.int32))
        offset += T + n
    return np.vstack(arr_list), np.concatenate(pos_list)

def get_windows(X_pad, pos_batch, T=29, today=False):
    if today:
        idx = pos_batch[:, None] - np.arange(T - 1, -1, -1)[None, :]
    else:
        idx = pos_batch[:, None] - np.arange(T, 0, -1)[None, :]
    return X_pad[idx]

# 4. Sau chi so danh gia (Bang 1) & RMSE theo 5 thang + CV% (Bang 4, Bang 6)
def metrics(y_true, y_pred):
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    e = p - y  # Quy uoc: Bias = Du bao - Thuc te
    mse = float(np.mean(e ** 2))
    rmse = float(np.sqrt(mse))
    mae = float(np.mean(np.abs(e)))
    mask = y != 0
    mape = float(np.mean(np.abs(e[mask] / y[mask])) * 100.0)
    ss_res = float(np.sum(e ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else 0.0
    bias = float(np.mean(e))
    return {'RMSE': round(rmse, 4), 'MAE': round(mae, 4), 'R2': round(r2, 4),
            'MAPE': round(mape, 2), 'MSE': round(mse, 2), 'Bias': round(bias, 4)}

def monthly_rmse(test_df, pred_col, true_col='sales'):
    """Tinh RMSE 5 thang (Thang 8..12/2017), Trung binh, Std Dev (ddof=1) va CV% cho Bang 4 & Bang 6."""
    d = pd.to_datetime(test_df['date'])
    res = {}
    vals = []
    for m in [8, 9, 10, 11, 12]:
        sub = test_df[d.dt.month == m]
        r = float(np.sqrt(np.mean((sub[pred_col] - sub[true_col]) ** 2)))
        res[f'Thang_{m}'] = round(r, 2)
        vals.append(r)
    mean_r = float(np.mean(vals))
    std_r  = float(np.std(vals, ddof=1))
    cv_pct = (std_r / mean_r) * 100.0 if mean_r > 0 else 0.0
    res['Mean_5M'] = round(mean_r, 2)
    res['Std_5M']  = round(std_r, 2)
    res['CV_pct']  = round(cv_pct, 2)
    return res

# 5. Ham Chi phi ton kho (Bang 7 & Bang 8)
def z_critical(ratio_cs_ch):
    cr = float(ratio_cs_ch) / (float(ratio_cs_ch) + 1.0)
    return float(norm.ppf(cr))

def formula_cost(rmse, bias=0.0, N=76500, Ch=0.5, Cs=5.0, z=1.65, service_loss=0.05):
    """Cong thuc tinh thang khop Bang 7 cua bai bao."""
    short_cost = Cs * N * service_loss * rmse
    hold_cost  = Ch * N * (z * rmse + max(0.0, bias))
    return round(hold_cost), round(short_cost), round(hold_cost + short_cost)

def simulate_cost(y_true, y_pred, sigma=None, Ch=0.5, Cs=5.0, z=1.65):
    """Mo phong ton kho tung ngay tren 76.500 dong tap Test."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    if sigma is None:
        sigma = float(np.sqrt(np.mean((p - y) ** 2)))
    S = p + z * sigma
    I = np.maximum(0.0, S - y)
    B = np.maximum(0.0, y - S)
    hold_cost  = float(Ch * np.sum(I))
    short_cost = float(Cs * np.sum(B))
    return {
        'Holding_Cost': round(hold_cost),
        'Shortage_Cost': round(short_cost),
        'Total_Cost': round(hold_cost + short_cost),
        'Avg_Inventory': round(float(np.mean(I)), 2),
        'Avg_Shortage': round(float(np.mean(B)), 2),
        'Service_Level_pct': round(float(np.mean(y <= S) * 100.0), 2)
    }

# 6. Ham luu ket qua va kiem tra chuan file du bao B01..B06
def save_run(root_dir, run_id, params, test_df, pred_col, extra=None):
    os.makedirs(f'{root_dir}/runs', exist_ok=True)
    os.makedirs(f'{root_dir}/preds', exist_ok=True)
    m = metrics(test_df['sales'], test_df[pred_col])
    m_month = monthly_rmse(test_df, pred_col)
    info = {'run_id': run_id, 'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
            'seed': SEED, 'params': params, 'metrics': m, 'monthly_rmse': m_month}
    if extra: info.update(extra)
    with open(f'{root_dir}/runs/{run_id}.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2, ensure_ascii=False)
    cols = ['date', 'store', 'item', 'sales', pred_col]
    out_df = test_df[cols].sort_values(['store', 'item', 'date']).reset_index(drop=True)
    out_df.to_parquet(f'{root_dir}/preds/{run_id}_preds.parquet', index=False)
    return info

def verify_pred_file(parquet_path):
    df = pd.read_parquet(parquet_path)
    pred_cols = [c for c in df.columns if c.startswith('pred_')]
    assert len(df) == 76500, f'Sai so dong: {len(df)} (ky vong 76500)'
    assert df.isna().sum().sum() == 0, 'Co gia tri NaN trong du bao!'
    assert len(pred_cols) == 1, 'Phai co dung 1 cot pred_<mo_hinh>'
    return True, pred_cols[0], metrics(df['sales'], df[pred_cols[0]]), monthly_rmse(df, pred_cols[0])
