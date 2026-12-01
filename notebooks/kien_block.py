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
