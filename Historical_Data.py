import requests
import pandas as pd

url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart/range"
querystring = {"vs_currency":"usd","from":"1725978600","to":"1757514600","precision":"4"}
headers = {"x-cg-demo-api-key": "CG-eirfmDvQDqH8NvqZSu1RFBiu"}

try:
    response = requests.get(url, headers=headers, params=querystring)
    response.raise_for_status()
    data = response.json()

    prices_df = pd.DataFrame(data['prices'], columns=['Timestamp', 'Price'])
    market_caps_df = pd.DataFrame(data['market_caps'], columns=['Timestamp', 'Market Cap'])
    total_volumes_df = pd.DataFrame(data['total_volumes'], columns=['Timestamp', 'Total Volume'])

    df = pd.merge(prices_df, market_caps_df, on='Timestamp')
    df = pd.merge(df, total_volumes_df, on='Timestamp')

    df['Timestamp'] = pd.to_datetime(df['Timestamp'], unit='ms')

    print("Successfully converted the data into a table:")
    print(df.head())

    df.to_csv('bitcoin_market_data.csv', index=False)
    print("\nData saved to bitcoin_market_data.csv")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")