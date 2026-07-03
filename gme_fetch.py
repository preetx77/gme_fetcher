from pytrends.request import TrendReq
import pandas as pd

pytrends = TrendReq(hl="en-US", tz=360)

terms = ["gamestop stock", "GME stock"]

pytrends.build_payload(
    terms,
    timeframe="2020-11-15 2021-03-31",
    geo="US"
)

df = pytrends.interest_over_time()

if "isPartial" in df.columns:
    df = df.drop(columns=["isPartial"])

print("\nGoogle Trends Data\n")
print(df)

print("\nPeak Analysis\n")

for term in terms:
    peak_value = df[term].max()
    peak_date = df[term].idxmax()

    print(f"{term}")
    print(f"Peak Value : {peak_value}")
    print(f"Peak Date  : {peak_date.date()}")
    print()

print("Summary\n")

overall_term = df.max().idxmax()
overall_peak = df.max().max()
overall_date = df[overall_term].idxmax()

print("Highest Search Term :", overall_term)
print("Peak Value          :", overall_peak)
print("Peak Date           :", overall_date.date())

print("\nPost Peak Data\n")
print(df[df.index >= overall_date])

print("\nStatistics\n")
print(df.describe())
