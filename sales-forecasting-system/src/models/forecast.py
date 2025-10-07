import pandas as pd
def simple_forecast(df):
    # Very small working baseline: return last value as next prediction
    if 'y' in df.columns:
        last = df['y'].iloc[-1]
        return {'next_month_pred': float(last)}
    else:
        return {'error': 'Input CSV must contain y column'}
