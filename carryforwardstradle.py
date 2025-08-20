import requests
from tabulate import tabulate

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.nseindia.com"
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
    session.get("https://www.nseindia.com", headers=HEADERS)
    response = session.get(url, headers=HEADERS, params=params)

    if response.status_code == 200:
        return response.json().get("data", [])
    else:
        raise Exception(f"❌ Failed to fetch {option_type} {strike_price}: {response.status_code}")

def carry_forward_straddles():
    print("\n📊 Strategy: Sell ATM CE & PE Daily and Hold Till Expiry\n")

    ce_positions = []  # List of tuples: (strike, entry_price, day_index)
    pe_positions = []
    premiums_collected = 0
    trade_log = []

    for day_index in range(0, 19):  # Adjust day range as per expiry
        try:
            # Use last day's underlying value to decide today's ATM
            ref_day = day_index - 1 if day_index > 0 else 0
            ce_temp = fetch_option_data("CE", 48100)  # Any valid strike just to get underlying
            underlying = ce_temp[ref_day]["FH_UNDERLYING_VALUE"]
            atm_strike = round_to_nearest_100(underlying)

            # Fetch ATM CE & PE data
            ce_data = fetch_option_data("CE", atm_strike)
            pe_data = fetch_option_data("PE", atm_strike)

            ce_entry = ce_data[day_index]["FH_OPENING_PRICE"]
            pe_entry = pe_data[day_index]["FH_OPENING_PRICE"]
            date = ce_data[day_index]["FH_TIMESTAMP"]

            ce_positions.append((atm_strike, ce_entry, day_index))
            pe_positions.append((atm_strike, pe_entry, day_index))

            daily_total = ce_entry + pe_entry
            premiums_collected += daily_total

            trade_log.append([date, atm_strike, ce_entry, pe_entry, daily_total, premiums_collected])
        except Exception as e:
            trade_log.append([f"Error on Day {day_index}", "-", "-", "-", "-", f"{e}"])

    # On Expiry: Square off all open positions
    total_loss = 0
    for strike, entry_price, idx in ce_positions:
        ce_data = fetch_option_data("CE", strike)
        ce_expiry_close = ce_data[-1]["FH_CLOSING_PRICE"]
        total_loss += ce_expiry_close

    for strike, entry_price, idx in pe_positions:
        pe_data = fetch_option_data("PE", strike)
        pe_expiry_close = pe_data[-1]["FH_CLOSING_PRICE"]
        total_loss += pe_expiry_close

    final_profit = premiums_collected - total_loss

    # Display log
    print(tabulate(
        trade_log,
        headers=["Date", "ATM", "CE Entry", "PE Entry", "Premium", "Total Premium So Far"],
        tablefmt="pretty"
    ))

    print(f"\n💰 Total Premium Collected: ₹{premiums_collected:.2f}")
    print(f"📉 Total Expiry Close Loss (CE+PE): ₹{total_loss:.2f}")
    print(f"✅ Final Net P&L on Expiry: ₹{final_profit:.2f}")

# Run
carry_forward_straddles()
