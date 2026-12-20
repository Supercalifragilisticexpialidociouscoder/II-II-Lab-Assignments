"""
FAI & DA Lab - Week 2 : Data Cleaning & Manipulation with NumPy and Pandas
Dataset : Titanic passenger data (891 rows, seaborn-data)
Steps   : load -> inspect -> remove duplicates -> handle missing values ->
          fix data types -> filter / sort / group / aggregate ->
          compare NumPy vectorised calculation with a plain Python loop
"""
import time

import numpy as np
import pandas as pd

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
pd.set_option("display.width", 95)
pd.set_option("display.max_columns", 20)


def title(text):
    print("\n" + "=" * 70 + f"\n {text}\n" + "=" * 70)


# ---------------- 1. Load ----------------
try:
    df = pd.read_csv("titanic.csv")
except FileNotFoundError:
    df = pd.read_csv(URL)                      # download if local copy missing
title("1. DATASET LOADED")
print("Shape:", df.shape)
print(df.head())

# ---------------- 2. Inspect ----------------
title("2. INSPECTION - data types and missing values")
report = pd.DataFrame({"dtype": df.dtypes.astype(str),
                       "missing": df.isnull().sum(),
                       "missing_%": (df.isnull().mean() * 100).round(1)})
print(report[report["missing"] > 0])
print("\nDuplicate rows:", df.duplicated().sum())

# ---------------- 3. Remove duplicates ----------------
title("3. REMOVING DUPLICATE ROWS")
n = len(df)
df = df.drop_duplicates().reset_index(drop=True)     # before filling values
print(f"Rows before: {n}  after: {len(df)}  removed: {n - len(df)}")

# ---------------- 4. Handle missing values ----------------
title("4. HANDLING MISSING VALUES")
df = df.drop(columns=["deck"])                 # 77% missing -> drop column
print("Dropped 'deck' (too many missing values)")
df["age"] = df.groupby(["sex", "pclass"])["age"].transform(lambda s: s.fillna(s.median()))
print("Filled 'age' with median age of same sex + class")
for col in ["embarked", "embark_town"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("Filled 'embarked' / 'embark_town' with the most frequent value")
print("Missing values left:", int(df.isnull().sum().sum()))

# ---------------- 5. Fix data types ----------------
title("5. FIXING INCORRECT DATA TYPES")
before = df.dtypes.astype(str)
df["age"] = df["age"].round().astype(int)
df["survived"] = df["survived"].astype(bool)
for col in ["sex", "embarked", "class", "who", "embark_town"]:
    df[col] = df[col].astype("category")
df = df.drop(columns=["alive"])                # duplicate of 'survived'
changed = pd.DataFrame({"before": before, "after": df.dtypes.astype(str)}).dropna()
print(changed[changed["before"] != changed["after"]])
print(f"Memory used: {df.memory_usage(deep=True).sum() / 1024:.1f} KB")

# ---------------- 6. Filter, sort, group, aggregate ----------------
title("6. FILTER / SORT / GROUP / AGGREGATE")
rich_women = df[(df["sex"] == "female") & (df["pclass"] == 1) & (df["fare"] > 100)]
print(f"First-class women who paid > 100: {len(rich_women)}, "
      f"survival rate {rich_women['survived'].mean():.0%}")

print("\nTop 5 fares:")
print(df.sort_values("fare", ascending=False)[["pclass", "sex", "age", "fare",
                                               "survived"]].head())

print("\nSurvival rate (%) by sex and class:")
print((df.pivot_table(index="sex", columns="class", values="survived",
                      aggfunc="mean", observed=True) * 100).round(1))

print("\nStatistics by class:")
print(df.groupby("class", observed=True).agg(passengers=("survived", "size"),
                                             survived=("survived", "sum"),
                                             avg_age=("age", "mean"),
                                             avg_fare=("fare", "mean")).round(1))

# ---------------- 7. NumPy vectorised vs Python loop ----------------
title("7. NUMPY VECTORISED vs PYTHON LOOP")
fares = np.tile(df["fare"].to_numpy(), 1200)          # ~1 million values
rate = 105.0                                          # GBP -> INR

start = time.perf_counter()
loop_result = []
for f in fares:                                       # plain Python loop
    loop_result.append(round(f * rate * 1.18, 2))     # convert + 18% tax
t_loop = time.perf_counter() - start

start = time.perf_counter()
vec_result = np.round(fares * rate * 1.18, 2)         # one vectorised expression
t_vec = time.perf_counter() - start

print(f"Values processed   : {len(fares):,}")
print(f"Python loop time   : {t_loop * 1000:8.1f} ms")
print(f"NumPy vector time  : {t_vec * 1000:8.1f} ms")
print(f"Speed-up           : {t_loop / t_vec:8.1f}x faster")
print(f"Results identical  : {np.allclose(loop_result, vec_result)}")

df.to_csv("titanic_clean.csv", index=False)
print("\nCleaned data saved to titanic_clean.csv", df.shape)
