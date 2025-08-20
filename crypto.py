import requests
from tabulate import tabulate

def fetch_banknifty_option_prices(
    start_date="01-06-2025",
    end_date="26-07-2025",
    expiry="26-JUN-2025",
    strike_price="56100",
    option_type="CE"
):
    url = "https://www.nseindia.com/api/historicalOR/foCPV"
    params = {
        "from": start_date,
        "to": end_date,
        "instrumentType": "OPTIDX",
        "symbol": "BANKNIFTY",
        "year": "2025",
        "expiryDate": expiry,
        "optionType": option_type,
        "strikePrice": strike_price
    }

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json"
    }

    session = requests.Session()
    session.get("https://www.nseindia.com", headers=headers)  # Initialize session
    response = session.get(url, headers=headers, params=params)

    if response.status_code == 200:
        data = response.json().get("data", [])
        if not data:
            print("No data available for the given criteria.")
            return

        table = [
            [entry["FH_TIMESTAMP"], entry["FH_OPENING_PRICE"], entry["FH_CLOSING_PRICE"]]
            for entry in data
        ]
        print(tabulate(table, headers=["Date", "Open Price", "Close Price"], tablefmt="pretty"))
    else:
        print(f"❌ Failed to fetch data. Status Code: {response.status_code}")

# Call the function
fetch_banknifty_option_prices()
fetch_banknifty_option_prices(option_type="PE")
