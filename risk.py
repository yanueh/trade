def calculate_lot(balance, risk_percent, sl_pips):
    risk_amount = balance * (risk_percent / 100)
    pip_value = 1     # XAUUSD lot 0.01 ≈ $1 / 100 pips
    lot = risk_amount / (sl_pips * pip_value)
    return round(max(lot, 0.01), 2)