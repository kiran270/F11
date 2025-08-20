import yfinance as yf
import pandas as pd

symbols = ['BTC-USD', 'ETH-USD', 'LTC-USD', 'XRP-USD']
start = pd.Timestamp.today() - pd.Timedelta(days=15)

data_close = {}
data_open = {}
volumes = {}

for symbol in symbols:
    df = yf.download(symbol, start=start, interval="30m", progress=False)
    if not df.empty:
        data_close[symbol] = df['Close']
        data_open[symbol] = df['Open']
        volumes[symbol] = df['Volume']
    else:
        print(f"⚠️ Warning: No data for {symbol}")

if data_close:
    df_close = pd.concat(data_close.values(), axis=1)
    df_open = pd.concat(data_open.values(), axis=1)
    df_vol = pd.concat(volumes.values(), axis=1)

    df_close.columns = data_close.keys()
    df_open.columns = data_open.keys()
    df_vol.columns = volumes.keys()

    df_close.dropna(inplace=True)
    df_open = df_open.loc[df_close.index]
    df_vol = df_vol.loc[df_close.index]

    df_close.index = df_close.index.tz_convert('Asia/Kolkata')
    df_open.index = df_open.index.tz_convert('Asia/Kolkata')
    df_vol.index = df_vol.index.tz_convert('Asia/Kolkata')

    df = pd.DataFrame(index=df_close.index)
    df['CRYPTO_IDX'] = df_close.mean(axis=1)
    df['VOLUME'] = df_vol.mean(axis=1)
    df['OPEN_IDX'] = df_open.mean(axis=1)

    def classify_volume(row):
        if row['CRYPTO_IDX'] > row['OPEN_IDX']:
            return "Positive Volume"
        elif row['CRYPTO_IDX'] < row['OPEN_IDX']:
            return "Negative Volume"
        else:
            return "Neutral Volume"

    df['Volume Type'] = df.apply(classify_volume, axis=1)

    print(df[['OPEN_IDX', 'CRYPTO_IDX', 'VOLUME', 'Volume Type']].tail(15))

else:
    print("❌ No valid crypto data retrieved.")
