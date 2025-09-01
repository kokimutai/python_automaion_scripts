import requests
import datetime
import pandas as pd

base = "usd"
targets = ['KES','NGN','ZAR','TZS','UGX','USD','GHS','EUR','RWF','GBP']

today = datetime.date.today()
start_date = datetime.date(2024, 4, 1)

rows = []

current = start_date
while current <= today:
    date = current.replace(day=1)
    date_str = date.strftime("%Y-%m-%d")
    month_str = date.strftime("%Y-%m")  # month only

    url = f"https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{date_str}/v1/currencies/{base}.json"
    resp = requests.get(url)

    if resp.status_code == 200:
        data = resp.json().get(base, {})
        for cur in targets:
            rate = data.get(cur.lower())
            rows.append({
                "Month": month_str,
                "Currency": cur,
                "Rate": rate
            })
    else:
        for cur in targets:
            rows.append({
                "Month": month_str,
                "Currency": cur,
                "Rate": None
            })

    # move to next month
    if date.month == 12:
        current = date.replace(year=date.year + 1, month=1)
    else:
        current = date.replace(month=date.month + 1)

# Convert to DataFrame
df = pd.DataFrame(rows, columns=["Month", "Currency", "Rate"])

# Save to CSV
df.to_csv("exchange_rates_long_since_2024.csv", index=False)

print("\n✅ Saved results to exchange_rates_long_since_2024.csv")
print(df.head(20))
