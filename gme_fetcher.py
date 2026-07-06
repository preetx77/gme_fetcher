from pytrends.request import TrendReq
import time

print("=" * 60)
print("GOOGLE TRENDS ANALYSIS - GAMESTOP")
print("=" * 60)

pytrends = TrendReq(hl="en-US", tz=360)

keywords = ["gamestop stock", "GME stock"]

print("\nFetching Google Trends data...")

pytrends.build_payload(
    keywords,
    timeframe="2020-11-15 2021-03-31",
    geo="US"
)

time.sleep(2)

df = pytrends.interest_over_time()

if "isPartial" in df.columns:
    df = df.drop(columns=["isPartial"])

print("\nGoogle Trends Data")
print("-" * 60)
print(df)

print("\nDataset Information")
print("-" * 60)
print("Rows    :", df.shape[0])
print("Columns :", df.shape[1])
print("Column Names :", list(df.columns))

print("\nPeak Analysis")
print("-" * 60)

for word in keywords:

    peak = df[word].max()
    peak_date = df[word].idxmax()

    print("Search Term :", word)
    print("Peak Value  :", peak)
    print("Peak Date   :", peak_date.date())
    print()

print("Overall Highest Search")
print("-" * 60)

highest_term = df.max().idxmax()
highest_value = df.max().max()
highest_date = df[highest_term].idxmax()

print("Keyword :", highest_term)
print("Value   :", highest_value)
print("Date    :", highest_date.date())

print("\nData After Peak")
print("-" * 60)

post_peak = df[df.index >= highest_date]

print(post_peak)

print("\nStatistics")
print("-" * 60)

print(df.describe())

print("\nAverage Search Interest")
print("-" * 60)

for word in keywords:
    print(word, ":", round(df[word].mean(), 2))

print("\nMaximum Search Interest")
print("-" * 60)

for word in keywords:
    print(word, ":", df[word].max())

print("\nMinimum Search Interest")
print("-" * 60)

for word in keywords:
    print(word, ":", df[word].min())

print("\nGoogle Trends Analysis Completed")
print("=" * 60)
