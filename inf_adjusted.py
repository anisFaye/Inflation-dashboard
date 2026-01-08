import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("US_inflation_rates.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

def get_cpi_for_year(year):
    year_data = df[df["date"].dt.year == year]
    return year_data.iloc[-1]["value"] 


def adjust_inflation(amount, from_year, to_year):
    cpi_from = get_cpi_for_year(from_year)
    cpi_to = get_cpi_for_year(to_year)
    adjusted_amt = amount * (cpi_to / cpi_from)
    return round(adjusted_amt, 2)

while True:
    amount = float(input("Enter amount (Ctrl+C to quit): "))
    from_year = int(input("From year: "))
    to_year = int(input("To year: "))

    result = adjust_inflation(amount, from_year, to_year)
    print(f"${amount} in {from_year} is worth ${result} in {to_year}\n")
