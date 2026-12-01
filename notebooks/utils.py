# =====================================================================
# utils.py - Do an IS403 (tai hien Alsaif 2026) - Ban 11-11-2026-v2
# Ham dung chung cho ca nhom. Moi Notebook nap bang: from utils import *
# Nguoi phu trach: Anh Khoi. Ham apply_train_only_features: Trung Kien.
# =====================================================================
import os
import re
import json
import time
import hashlib
import numpy as np
import pandas as pd
from scipy.stats import norm
 
UTILS_VERSION = '11-11-2026-v2'
SEED = 42
 
# ---------------------------------------------------------------------
# 1. Cac moc thoi gian: 3 Fold mo rong (C1-C5), tap Test chinh thuc (D6-D8)
# ---------------------------------------------------------------------
FOLDS = [
    ('2013-01-01', '2016-07-31', '2016-08-01', '2016-11-30'),  # Fold 1
    ('2013-01-01', '2016-11-30', '2016-12-01', '2017-03-31'),  # Fold 2
    ('2013-01-01', '2017-03-31', '2017-04-01', '2017-07-31'),  # Fold 3
]
FINAL = ('2013-01-01', '2017-07-31', '2017-08-01', '2017-12-31')
 
# Moc train_end dung cho apply_train_only_features (Phan cong Tuan 2, Muc 2.1)
TRAIN_END_FINAL = '2017-07-31'   # feat_full_v2: huan luyen B01-B02, du bao Test B01-B06
TRAIN_END_VAL80 = '2016-08-30'   # feat_val80_v2: 80% ngay dau cua Train (V01-V06)
 
# Quy chuan file du bao (Phan cong Tuan 2, Muc 4)
PRED_SPECS = {
    'test': {'rows': 76500,  'days': 153, 'start': '2017-08-01', 'end': '2017-12-31'},
    'val':  {'rows': 167500, 'days': 335, 'start': '2016-08-31', 'end': '2017-07-31'},
}
PRED_COLS = ('pred_lr', 'pred_xgb', 'pred_cnn', 'pred_lstm', 'pred_gru', 'pred_cnnlstm')
MODEL_BY_NO = {'01': 'lr', '02': 'xgb', '03': 'cnn', '04': 'lstm', '05': 'gru', '06': 'cnnlstm'}
TEST_SALES_MEAN = 58.52          # Trung binh doanh so tap Test (Tai lieu 09, Muc 3.1)
N_SERIES = 500                   # 10 cua hang x 50 mat hang
 
 
def split_masks(df, tr_start, tr_end, va_start, va_end):
    d = pd.to_datetime(df['date'])
    tr = (d >= tr_start) & (d <= tr_end)
    va = (d >= va_start) & (d <= va_end)
    return tr.to_numpy(), va.to_numpy()
 
 
def early_stop_split(df, train_mask, val_ratio=0.20):
    """Cat 80% ngay dau / 20% ngay cuoi cua phan Train theo THOI GIAN (khong xao tron)."""
    d = pd.to_datetime(df.loc[train_mask, 'date'])
    uniq_dates = np.sort(d.unique())
    n_learn = int(np.floor(len(uniq_dates) * (1.0 - val_ratio)))
    last_learn_date = pd.Timestamp(uniq_dates[n_learn - 1])
    all_dates = pd.to_datetime(df['date'])
    learn_mask = train_mask & (all_dates <= last_learn_date).to_numpy()
    stop_mask = train_mask & (all_dates > last_learn_date).to_numpy()
    return learn_mask, stop_mask, last_learn_date
 
 
# ---------------------------------------------------------------------
# 2. Dac trung nen chong ro ri (luon .shift(1) truoc khi cuon/ewm)
# Luu y dong bo bao cao (Muc 2.2.1): Ham add_features() duoi day tao nhanh
# 5 bien tre dai dien [1, 7, 14, 21, 28] phuc vu kiem thu nhanh leak_test();
# bo Parquet chinh thuc (feat_base_v1 / feat_full_v2 / feat_val80_v2, 66 cot)
# chua day du 28 dac trung do tre truc tiep (lag_1 den lag_28), cua so truot
# mean/std (7, 14, 30) va EWM (span 7, 30), tat ca deu tinh tren .shift(1).
# ---------------------------------------------------------------------
def add_features(df):
    out = df.sort_values(['store', 'item', 'date']).reset_index(drop=True).copy()
    d = pd.to_datetime(out['date'])
    out['year'] = d.dt.year
    out['month'] = d.dt.month
    out['day'] = d.dt.day
    out['week'] = d.dt.isocalendar().week.astype(int)
    out['dayofweek'] = d.dt.dayofweek
    out['quarter'] = d.dt.quarter
    out['dayofyear'] = d.dt.dayofyear
    out['is_month_start'] = d.dt.is_month_start.astype(int)
    out['is_month_end'] = d.dt.is_month_end.astype(int)
    out['is_quarter_start'] = d.dt.is_quarter_start.astype(int)
    out['is_quarter_end'] = d.dt.is_quarter_end.astype(int)
    out['is_year_start'] = d.dt.is_year_start.astype(int)
    out['is_year_end'] = d.dt.is_year_end.astype(int)
    for col, period in [('month', 12.0), ('dayofweek', 7.0), ('dayofyear', 365.25)]:
        out[f'{col}_sin'] = np.sin(2 * np.pi * out[col] / period)
        out[f'{col}_cos'] = np.cos(2 * np.pi * out[col] / period)
    g = out.groupby(['store', 'item'])['sales']
    # 5 moc tre dai dien cho leak_test(); bo Parquet chinh thuc co du 28 cot lag_1..lag_28
    for k in [1, 7, 14, 21, 28]:
        out[f'lag_{k}'] = g.shift(k).fillna(0.0)
    s1 = g.shift(1)
    keys = [out['store'], out['item']]
    for w in [7, 14, 30]:
        r = s1.groupby(keys).rolling(w, min_periods=1)
        out[f'mean_{w}'] = r.mean().reset_index(level=[0, 1], drop=True).fillna(0.0)
        out[f'std_{w}'] = r.std(ddof=1).reset_index(level=[0, 1], drop=True).fillna(0.0)
    for span in [7, 30]:
        out[f'ewm_{span}'] = s1.groupby(keys).transform(
            lambda x: x.ewm(span=span, adjust=False).mean()).fillna(0.0)
    return out
 
 
def leak_test(df):
    """Doi sales ngay t thanh 9999: dac trung ngay t KHONG doi, ngay t+1 PHAI doi -> (True, True)."""
    sub = df[(df['store'] == 1) & (df['item'] == 1)].copy().reset_index(drop=True)
    f1 = add_features(sub)
    sub2 = sub.copy()
    sub2.loc[100, 'sales'] = 9999
    f2 = add_features(sub2)
    check_cols = [c for c in f1.columns if c not in ('date', 'sales')]
    same_t = np.allclose(f1.loc[100, check_cols].to_numpy(float),
                         f2.loc[100, check_cols].to_numpy(float))
    diff_next = not np.allclose(f1.loc[101, check_cols].to_numpy(float),
                                f2.loc[101, check_cols].to_numpy(float))
    return bool(same_t), bool(diff_next)
 
 
# ---------------------------------------------------------------------
# 3. Cua so 3D cho 4 mang hoc sau (T = 29 ngay qua khu: t-29 .. t-1)
# ---------------------------------------------------------------------
def make_padded(df, feature_cols, T=29):
    df_sorted = df.sort_values(['store', 'item', 'date']).reset_index(drop=True)
    arr_list, pos_list = [], []
    offset = 0
    for _, grp in df_sorted.groupby(['store', 'item'], sort=False):
        vals = grp[feature_cols].to_numpy(np.float32)
        pad = np.zeros((T, vals.shape[1]), dtype=np.float32)
        arr_list.append(np.vstack([pad, vals]))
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
 
 
# ---------------------------------------------------------------------
# 4. Chi so danh gia (Bang 1) va RMSE theo 5 thang + CV% (Bang 4, Bang 6)
# ---------------------------------------------------------------------
def metrics(y_true, y_pred):
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    e = p - y                                  # Quy uoc: Bias = Du bao - Thuc te
    mse = float(np.mean(e ** 2))
    rmse = float(np.sqrt(mse))
    mae = float(np.mean(np.abs(e)))
    nz = y != 0
    mape = float(np.mean(np.abs(e[nz] / y[nz])) * 100.0)
    ss_res = float(np.sum(e ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else 0.0
    bias = float(np.mean(e))
    return {'RMSE': round(rmse, 4), 'MAE': round(mae, 4), 'R2': round(r2, 4),
            'MAPE': round(mape, 2), 'MSE': round(mse, 2), 'Bias': round(bias, 4)}
 
 
def monthly_rmse(test_df, pred_col, true_col='sales'):
    """RMSE tung thang 8..12/2017 (Bang 4) + Trung binh, Std (ddof=1), CV% (Bang 6).
    Mean_5M, Std_5M tinh tu 5 RMSE chua lam tron roi lam tron 2 chu so;
    CV_pct = Std_5M / Mean_5M x 100 tinh tu 2 so da lam tron (dung cach bai bao: 0.17/7.94 = 2.14%)."""
    d = pd.to_datetime(test_df['date'])
    err2 = (test_df[pred_col].to_numpy(float) - test_df[true_col].to_numpy(float)) ** 2
    res, vals = {}, []
    for m in (8, 9, 10, 11, 12):
        mask = ((d.dt.year == 2017) & (d.dt.month == m)).to_numpy()
        if not mask.any():
            raise ValueError(f'Khong co dong nao cua thang {m}/2017: day khong phai tap Test B01-B06?')
        r = float(np.sqrt(err2[mask].mean()))
        res[f'Thang_{m}'] = round(r, 2)
        vals.append(r)
    mean_r = round(float(np.mean(vals)), 2)
    std_r = round(float(np.std(vals, ddof=1)), 2)
    res['Mean_5M'] = mean_r
    res['Std_5M'] = std_r
    res['CV_pct'] = round(std_r / mean_r * 100.0, 2) if mean_r > 0 else 0.0
    return res
 
 
# ---------------------------------------------------------------------
# 5. Chi phi ton kho (Bang 7 va Bang 8)
# ---------------------------------------------------------------------
BIAS_COEF = 0.9545   # He so uoc luong nguoc tu Bang 7 cua bai bao (So nghi van N19)
 
 
def _round_half_up(x):
    return int(np.floor(float(x) + 0.5 + 1e-9))
 
 
def z_critical(ratio_cs_ch):
    """He so an toan z toi uu (Newsvendor): z = Phi^-1( Cs / (Cs + Ch) )."""
    r = float(ratio_cs_ch)
    return float(norm.ppf(r / (r + 1.0)))
 
 
def formula_cost(rmse, bias=0.0, N=76500, Ch=0.5, Cs=5.0, z=1.65,
                 service_loss=0.05, bias_coef=BIAS_COEF):
    """Cong thuc tinh thang doi chieu Bang 7 (N19). Tra ve (giu hang, thieu hang, tong), don vi USD.
    Giu hang  = Ch x N x (z x RMSE + bias_coef x max(bias, 0))
    Thieu hang = Cs x N x (service_loss x RMSE + bias_coef x max(-bias, 0))"""
    rmse, bias = float(rmse), float(bias)
    hold = Ch * N * (z * rmse + bias_coef * max(bias, 0.0))
    short = Cs * N * (service_loss * rmse + bias_coef * max(-bias, 0.0))
    h, s = _round_half_up(hold), _round_half_up(short)
    return h, s, h + s
 
 
def simulate_cost(y_true, y_pred, sigma=None, Ch=0.5, Cs=5.0, z=1.65):
    """Mo phong ton kho tung ngay: S = du bao 1 ngay + z x sigma; I = max(0, S-D); B = max(0, D-S).
    sigma = None -> dung RMSE cua chinh du bao nay (sigma_Test)."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    if sigma is None:
        sigma = float(np.sqrt(np.mean((p - y) ** 2)))
    S = p + z * float(sigma)
    inv = np.maximum(0.0, S - y)
    short = np.maximum(0.0, y - S)
    hold_cost = float(Ch * np.sum(inv))
    short_cost = float(Cs * np.sum(short))
    return {
        'Holding_Cost': round(hold_cost),
        'Shortage_Cost': round(short_cost),
        'Total_Cost': round(hold_cost + short_cost),
        'Avg_Inventory': round(float(np.mean(inv)), 2),
        'Avg_Shortage': round(float(np.mean(short)), 2),
        'Service_Level_pct': round(float(np.mean(y <= S) * 100.0), 2),
    }
 
 
# ---------------------------------------------------------------------
# 6. Luu ket qua chay va kiem tra chuan file du bao B01..B06 / V01..V06
# ---------------------------------------------------------------------
_PRED_NAME_RE = re.compile(r'^([BV])(\d{2})_([a-z]+)(?:_val)?_preds\.parquet$')
 
 
def _json_default(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return str(o)
 
 
def _need(cond, msg):
    if not cond:
        raise ValueError(msg)
 
 
def verify_pred_file(parquet_path, kind=None):
    """Kiem tra 1 file du bao theo Phan cong Tuan 2, Muc 4.
    kind='test' (B01..B06: 76.500 dong, 01/08-31/12/2017) hoac 'val' (V01..V06: 167.500 dong,
    31/08/2016-31/07/2017). kind=None -> tu doan tu ten file (B... hoac V...).
    Dat chuan -> tra ve (True, ten_cot_pred, metrics, monthly_rmse); kind='val' thi monthly_rmse = None.
    Sai chuan -> bao loi ValueError neu ro ly do."""
    fname = os.path.basename(str(parquet_path))
    mt = _PRED_NAME_RE.match(fname)
    if kind is None:
        _need(mt is not None, f"Ten file '{fname}' sai chuan (vd B01_lr_preds.parquet, "
                              "V01_lr_val_preds.parquet); hoac truyen kind='test'/'val'.")
        kind = 'test' if mt.group(1) == 'B' else 'val'
    _need(kind in PRED_SPECS, "kind phai la 'test' hoac 'val'")
    if mt is not None:
        _need((mt.group(1) == 'B') == (kind == 'test'), f"Ten file '{fname}' khong hop kind='{kind}'")
        _need(MODEL_BY_NO.get(mt.group(2)) == mt.group(3),
              f"Ten file '{fname}': ma {mt.group(1)}{mt.group(2)} phai di voi "
              f"'{MODEL_BY_NO.get(mt.group(2))}', khong phai '{mt.group(3)}'")
    spec = PRED_SPECS[kind]
    df = pd.read_parquet(parquet_path)
 
    # 1) Cot: dung 5 cot [date, store, item, sales, pred_<mo_hinh>]
    pred_cols = [c for c in df.columns if str(c).startswith('pred_')]
    _need(len(df.columns) == 5 and len(pred_cols) == 1
          and all(c in df.columns for c in ('date', 'store', 'item', 'sales')),
          f'Cot sai: {list(df.columns)}; can dung 5 cot date, store, item, sales, pred_<mo_hinh>')
    pc = pred_cols[0]
    _need(pc in PRED_COLS, f'Ten cot du bao {pc} khong hop le; chon trong {PRED_COLS}')
    if mt is not None:
        _need(pc == 'pred_' + mt.group(3), f'Cot {pc} khong khop ten file {fname}')
    # 2) So dong, o trong, gia tri huu han
    _need(len(df) == spec['rows'], f"Sai so dong: {len(df)} (ky vong {spec['rows']})")
    _need(int(df.isna().sum().sum()) == 0, 'Co o NaN trong file du bao!')
    _need(bool(np.isfinite(df[['sales', pc]].to_numpy(float)).all()), 'Co gia tri vo han (inf)!')
    # 3) Khoang ngay, so ngay, 500 chuoi x so ngay, khong trung
    d = pd.to_datetime(df['date'])
    _need(d.min() == pd.Timestamp(spec['start']) and d.max() == pd.Timestamp(spec['end']),
          f"Khoang ngay sai: {d.min().date()} .. {d.max().date()} "
          f"(ky vong {spec['start']} .. {spec['end']})")
    _need(d.nunique() == spec['days'], f"So ngay khac nhau: {d.nunique()} (ky vong {spec['days']})")
    _need(not df.duplicated(['date', 'store', 'item']).any(), 'Co dong trung (date, store, item)')
    per = df.groupby(['store', 'item']).size()
    _need(len(per) == N_SERIES and bool((per == spec['days']).all()),
          f"Phai du {N_SERIES} chuoi, moi chuoi {spec['days']} dong")
    _need(set(df['store'].unique()) == set(range(1, 11))
          and set(df['item'].unique()) == set(range(1, 51)),
          'store phai la 1..10 va item phai la 1..50')
    # 4) Doanh so that dung doan, du bao dung don vi goc (da inverse_transform)
    mean_y, mean_p = float(df['sales'].mean()), float(df[pc].mean())
    if kind == 'test':
        _need(abs(mean_y - TEST_SALES_MEAN) < 0.01,
              f'Trung binh sales Test = {mean_y:.3f}, ky vong {TEST_SALES_MEAN} -> sai doan Test?')
    _need(0.5 * mean_y <= mean_p <= 1.5 * mean_y,
          f'Trung binh du bao {mean_p:.2f} lech qua xa trung binh thuc {mean_y:.2f}: '
          'da inverse_transform ve don vi san pham chua?')
    met = metrics(df['sales'], df[pc])
    if met['RMSE'] < 4.0:
        print(f"[CANH BAO] RMSE = {met['RMSE']} < 4.0: nghi ro ri du lieu (quen .shift(1)?)")
    mm = monthly_rmse(df, pc) if kind == 'test' else None
    return True, pc, met, mm
 
 
def save_run(root_dir, run_id, params, test_df, pred_col, extra=None):
    """Luu json thong so vao /runs/ va file du bao .parquet vao /preds/.
    run_id dang 'B01_lr' (Test) hoac 'V01_lr_val' (Validation) -> file <run_id>_preds.parquet va
    tu dong chay verify_pred_file. run_id khac (vd 'thu_B01_lr') chi luu, khong kiem chuan."""
    kind = None
    mt = re.match(r'^([BV])\d{2}_', run_id)
    if mt:
        kind = 'test' if mt.group(1) == 'B' else 'val'
    cols = ['date', 'store', 'item', 'sales', pred_col]
    out_df = test_df[cols].copy()
    out_df['date'] = pd.to_datetime(out_df['date'])
    out_df = out_df.sort_values(['store', 'item', 'date']).reset_index(drop=True)
    info = {'run_id': run_id, 'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'), 'seed': SEED,
            'utils_version': UTILS_VERSION, 'params': params,
            'metrics': metrics(out_df['sales'], out_df[pred_col])}
    if kind == 'test':
        info['monthly_rmse'] = monthly_rmse(out_df, pred_col)
    if extra:
        info.update(extra)
    os.makedirs(f'{root_dir}/runs', exist_ok=True)
    os.makedirs(f'{root_dir}/preds', exist_ok=True)
    out_path = f'{root_dir}/preds/{run_id}_preds.parquet'
    out_df.to_parquet(out_path, index=False)
    with open(f'{root_dir}/runs/{run_id}.json', 'w', encoding='utf-8') as f:
        json.dump(info, f, indent=2, ensure_ascii=False, default=_json_default)
    if kind:
        verify_pred_file(out_path, kind)
    return info


#---------------------------------------------------------------------
# 7. Ham dac trung chi dung Train (Causal STL mot phia - 0 ro ri, 0 lech phan phoi)
#---------------------------------------------------------------------
from statsmodels.tsa.seasonal import STL

def apply_train_only_features(df_base, train_end):
    """Tinh 4 cot trung binh nhom & cheo (dailyavg, monthlyavg, item_rank, store_perf) va
    3 cot phan ra STL nhan qua (stl_trend, stl_seasonal, stl_resid, period=7, .shift(1))
    CHI fit tham so tren du lieu date <= train_end (0 ro ri tuong lai, 0 lech phan phoi Train-Val-Test)."""
    out = df_base.sort_values(['store', 'item', 'date']).reset_index(drop=True).copy()
    d = pd.to_datetime(out['date'])
    if 'dayofweek' not in out.columns:
        out['dayofweek'] = d.dt.dayofweek
    if 'month' not in out.columns:
        out['month'] = d.dt.month

    te = pd.Timestamp(train_end)
    tr = out.loc[(d <= te).to_numpy()]
    global_mean = float(tr['sales'].mean()) if len(tr) > 0 else 1.0

    # (a) 4 cot trung binh nhom & dac trung cheo chi fit tren date <= train_end (Ma F15-F16, N3, N28)
    d_map = tr.groupby(['store', 'item', 'dayofweek'])['sales'].mean().rename('dailyavg')
    m_map = tr.groupby(['store', 'item', 'month'])['sales'].mean().rename('monthlyavg')
    i_map = tr.groupby('item')['sales'].mean().rank(ascending=True, method='first').rename('item_rank')
    s_map = (tr.groupby('store')['sales'].mean() / global_mean).rename('store_perf')

    for c in ('dailyavg', 'monthlyavg', 'item_rank', 'store_perf'):
        if c in out.columns:
            out = out.drop(columns=[c])

    out = out.merge(d_map, on=['store', 'item', 'dayofweek'], how='left')
    out = out.merge(m_map, on=['store', 'item', 'month'], how='left')
    out = out.merge(i_map, on='item', how='left')
    out = out.merge(s_map, on='store', how='left')

    out['dailyavg']   = out['dailyavg'].fillna(global_mean).astype(np.float32)
    out['monthlyavg'] = out['monthlyavg'].fillna(global_mean).astype(np.float32)
    out['item_rank']  = out['item_rank'].fillna(25.5).astype(np.float32)
    out['store_perf'] = out['store_perf'].fillna(1.0).astype(np.float32)

    # (b) Phan ra STL nhan qua mot phia (Causal STL - khac phuc triet de N29):
    # - Mua vu tuan (stl_seasonal): uoc luong bang STL(y_tr, period=7, robust=True) CHI tren date <= train_end,
    #   lay trung binh theo 7 thu trong tuan (0..6) va ap dung dong nhat cho Train/Val/Test.
    # - Xu huong (stl_trend): lam muot mot phia ve qua khu EWM(span=14) tren chuoi da khu mua vu tuan (sales - full_s).
    # - Phan du (stl_resid): deseas - full_t.
    # - Tat ca 3 cot deu .shift(1) (dong 0 = 0.0) -> tai ngay t chi dung doanh so den ngay t-1 (chong ro ri 100%).
    n_total = len(out)
    stl_trend = np.zeros(n_total, dtype=np.float32)
    stl_seas  = np.zeros(n_total, dtype=np.float32)
    stl_resid = np.zeros(n_total, dtype=np.float32)

    for (_, _), grp in out.groupby(['store', 'item'], sort=False):
        idx = grp.index.to_numpy()
        g_dates = pd.to_datetime(grp['date'])
        g_dow = g_dates.dt.dayofweek.to_numpy()
        n_tr = int((g_dates <= te).sum())
        n_all = len(idx)
        y_all = grp['sales'].to_numpy(dtype=np.float64)
        y_tr  = y_all[:n_tr]
        dow_tr = g_dow[:n_tr]

        if n_tr >= 14:
            res = STL(y_tr, period=7, robust=True).fit()
            tr_s = res.seasonal
            seas_map = np.array(
                [tr_s[dow_tr == k].mean() if (dow_tr == k).any() else 0.0 for k in range(7)],
                dtype=np.float64
            )
            full_s = seas_map[g_dow]
        else:
            full_s = np.zeros(n_all, dtype=np.float64)

        deseas = y_all - full_s
        full_t = pd.Series(deseas).ewm(span=14, adjust=False).mean().to_numpy(dtype=np.float64)
        full_r = deseas - full_t

        sh_t = np.empty(n_all, dtype=np.float32)
        sh_s = np.empty(n_all, dtype=np.float32)
        sh_r = np.empty(n_all, dtype=np.float32)
        sh_t[0] = 0.0; sh_s[0] = 0.0; sh_r[0] = 0.0
        sh_t[1:] = full_t[:-1]
        sh_s[1:] = full_s[:-1]
        sh_r[1:] = full_r[:-1]

        stl_trend[idx] = sh_t
        stl_seas[idx]  = sh_s
        stl_resid[idx] = sh_r

    out['stl_trend']    = stl_trend
    out['stl_seasonal'] = stl_seas
    out['stl_resid']    = stl_resid
    return out

# === MULTISTEP_BLOCK_START (TUAN 3) ===
# Dich lui xa them (h - 1) ngay doi voi toan bo 39 bien lich su trong Parquet:
# 28 cot lag_1..lag_28 + 6 cot mean_*/std_* (7,14,30) + 2 cot ewm_* (7,30) + 3 cot stl_*
MULTISTEP_SHIFT_PREFIXES = (
    'lag_', 'mean_', 'std_', 'roll_', 'ewm_', 'stl_'
)

def get_multistep_shift_cols(df):
    """Trả về danh sách các cột đặc trưng dùng doanh số quá khứ cần dịch lùi thêm (h - 1) ngày."""
    return [c for c in df.columns if c.startswith(MULTISTEP_SHIFT_PREFIXES)]

def make_multistep_features(df, h, drop_na=True):
    """
    Cắt dữ liệu dự báo trực tiếp đa bước (Direct Multi-step) cho tầm xa h ngày (h = 1, 7, 14, 30).
    Quy ước thống nhất cho CẢ 6 mô hình (LR, XGBoost, CNN, LSTM, GRU, CNN-LSTM):
    - Ở h = 1: các đặc trưng quá khứ đã có .shift(1) sẵn -> dịch thêm 0 ngày.
    - Ở h > 1: dịch lùi thêm (h - 1) ngày trong từng chuỗi (store, item) cho mọi cột có dùng
      doanh số quá khứ (lag_*, mean_*, std_*, roll_*, ewm_*, stl_*).
    - Giữ nguyên đặc trưng lịch của ngày đích t và trung bình nhóm tính từ Train
      (dailyavg, monthlyavg, item_rank, store_perf) cùng nhãn mục tiêu sales.
    - Lưu ý cho 4 mạng học sâu (WindowSeq): nạp trực tiếp bảng trả về này và GIỮ NGUYÊN
      logic nhãn y như mốc h = 1 (KHÔNG dịch thêm y để tránh lỗi dịch kép).
    """
    if not isinstance(h, (int, np.integer)) or h < 1:
        raise ValueError(f"Tầm xa h phải là số nguyên >= 1, nhận được: {h}")

    df_out = df.sort_values(['store', 'item', 'date']).copy()
    shift_cols = get_multistep_shift_cols(df_out)

    if len(shift_cols) == 0:
        raise ValueError("Không tìm thấy cột đặc trưng quá khứ nào (lag_/mean_/std_/ewm_/stl_)!")

    shift_k = int(h) - 1
    if shift_k > 0:
        df_out[shift_cols] = (
            df_out.groupby(['store', 'item'], sort=False)[shift_cols].shift(shift_k)
        )
        if drop_na:
            df_out = df_out.dropna(subset=shift_cols).reset_index(drop=True)
    else:
        df_out = df_out.reset_index(drop=True)

    return df_out

def verify_multistep_no_leak(df_h1, df_h, h, test_start='2017-08-01'):
    """Kiểm chứng tự động hàm make_multistep_features: chống rò rỉ, đủ 76.500 dòng Test, 0 NaN."""
    s1_base = df_h1[(df_h1['store'] == 1) & (df_h1['item'] == 1)].copy()
    s1_h    = df_h[(df_h['store'] == 1) & (df_h['item'] == 1)].copy()

    s1_base['date_dt'] = pd.to_datetime(s1_base['date'])
    s1_h['date_dt']    = pd.to_datetime(s1_h['date'])

    target_dt = pd.Timestamp('2017-08-31')
    src_dt    = target_dt - pd.Timedelta(days=int(h))

    row_target = s1_h.loc[s1_h['date_dt'] == target_dt].iloc[0]
    row_base_t = s1_base.loc[s1_base['date_dt'] == target_dt].iloc[0]
    true_src_sales = float(s1_base.loc[s1_base['date_dt'] == src_dt, 'sales'].iloc[0])

    # 1. Kiểm tra lag_1 ngày 31/08/2017 phải khớp chính xác sales ngày (31/08 - h)
    ok_lag = np.isclose(float(row_target['lag_1']), true_src_sales, atol=1e-9)

    # 2. Kiểm tra đặc trưng lịch & trung bình nhóm ngày 31/08/2017 giữ nguyên
    keep_check = [c for c in ['dayofweek', 'month', 'dailyavg', 'monthlyavg', 'item_rank', 'store_perf'] if c in df_h.columns]
    ok_keep = all(np.isclose(float(row_target[c]), float(row_base_t[c]), atol=1e-9) for c in keep_check)

    # 3. Kiểm tra tập Test vẫn đủ 76.500 dòng và toàn bảng 0 NaN
    test_dt = pd.to_datetime(df_h['date'])
    n_test = int((test_dt >= pd.Timestamp(test_start)).sum())
    n_nan  = int(df_h.isna().sum().sum())
    ok_test = (n_test == 76500)
    ok_nan  = (n_nan == 0)

    passed = ok_lag and ok_keep and ok_test and ok_nan
    status = "DAT" if passed else "LOI"
    print(
        f"[{status}] h={h:2d} | Tổng dòng={len(df_h):,} | Test={n_test:,} (chuẩn 76,500) | "
        f"NaN={n_nan} | lag_1(31/08)={row_target['lag_1']:.2f} vs sales({src_dt.strftime('%d/%m')})={true_src_sales:.2f} | "
        f"Giữ nguyên lịch & nhóm={ok_keep}"
    )
    return passed
# === MULTISTEP_BLOCK_END (TUAN 3) ===
