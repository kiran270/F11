import requests
from tabulate import tabulate

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.nseindia.com/",
    "Connection": "keep-alive",
}

def round_to_nearest_100(value):
    return int(round(value / 100.0)) * 100

def fetch_option_data(option_type, strike_price):
    url = "https://www.nseindia.com/api/historicalOR/foCPV"
    params = {
        "from": "01-03-2025",
        "to": "27-03-2025",
        "instrumentType": "OPTIDX",
        "symbol": "BANKNIFTY",
        "year": "2025",
        "expiryDate": "27-MAR-2025",
        "optionType": option_type,
        "strikePrice": str(strike_price)
    }

    session = requests.Session()
    session.get("https://www.nseindia.com", headers=HEADERS)  # Set cookie
    response = session.get(url, headers=HEADERS, params=params)

    if response.status_code == 200:
        return response.json().get("data", [])
    else:
        raise Exception(f"Failed to fetch {option_type} data for {strike_price}: {response.status_code}")

def simulate_strategy():
    # Start with ATM 56100
    ce_data = fetch_option_data("CE", 48100)
    pe_data = fetch_option_data("PE", 48100)

    actions = []

    ce_entry = ce_data[0]['FH_OPENING_PRICE']
    pe_entry = pe_data[0]['FH_OPENING_PRICE']
    ce_strike = ce_data[0]['FH_STRIKE_PRICE']
    pe_strike = pe_data[0]['FH_STRIKE_PRICE']
    total_profit = 0

    for i in range(1, len(ce_data)):
        date = ce_data[i]["FH_TIMESTAMP"]
        ce_prev_close = ce_data[i - 1]["FH_CLOSING_PRICE"]
        pe_prev_close = pe_data[i - 1]["FH_CLOSING_PRICE"]
        underlying = ce_data[i - 1]["FH_UNDERLYING_VALUE"]

        profit_ce = round(ce_entry - ce_prev_close, 2)
        profit_pe = round(pe_entry - pe_prev_close, 2)

        ce_action = "Hold"
        pe_action = "Hold"

        # Replace CE if it's in profit
        if profit_ce > 0:
            new_strike = round_to_nearest_100(underlying)
            new_ce_data = fetch_option_data("CE", new_strike)
            ce_action = f"Close CE (₹{profit_ce}) ➜ New CE {new_strike} @ {new_ce_data[i]['FH_OPENING_PRICE']}"
            ce_entry = new_ce_data[i]['FH_OPENING_PRICE']
            ce_strike = new_strike
            ce_data = new_ce_data  # update CE leg
            total_profit += profit_ce

        # Replace PE if it's in profit
        if profit_pe > 0:
            new_strike = round_to_nearest_100(underlying)
            new_pe_data = fetch_option_data("PE", new_strike)
            pe_action = f"Close PE (₹{profit_pe}) ➜ New PE {new_strike} @ {new_pe_data[i]['FH_OPENING_PRICE']}"
            pe_entry = new_pe_data[i]['FH_OPENING_PRICE']
            pe_strike = new_strike
            pe_data = new_pe_data  # update PE leg
            total_profit += profit_pe

        actions.append([
            date, ce_action, profit_ce, ce_strike,
            pe_action, profit_pe, pe_strike
        ])

    print(tabulate(
        actions,
        headers=["Date", "CE Action", "CE P/L", "CE Strike", "PE Action", "PE P/L", "PE Strike"],
        tablefmt="pretty"
    ))

    print(f"\n✅ Total Strategy Profit: ₹{round(total_profit, 2)}")

# Run the strategy
# simulate_strategy()
sellstradle_DailyCloseonexpiray()
