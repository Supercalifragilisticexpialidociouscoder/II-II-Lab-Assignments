# Week 2 - Data Cleaning & Manipulation with NumPy and Pandas

**Aim:** Load a real-world dataset (Titanic) into a Pandas DataFrame; inspect it, handle missing values, incorrect data types and duplicates; filter, sort, group and aggregate the data; and compare a NumPy vectorised calculation with an equivalent Python loop.

## Files

- [`data_cleaning.py`](data_cleaning.py)
- [`titanic.csv`](titanic.csv)
- [`titanic_clean.csv`](titanic_clean.csv)

## Output

**Program output (1/2)**

![Program output (1/2)](output/output_1.png)

**Program output (2/2)**

![Program output (2/2)](output/output_2.png)

## Observation

- Inspection found missing values in age (19.9%), deck (77.2%) and embarked / embark_town (2 rows), plus 107 duplicate rows.
- Duplicates were removed first. 'deck' was dropped because most of it was empty. Age was filled with the median age of passengers of the same sex and class, and embarked with the most common port.
- Data types were corrected: age became int, survived became bool, and text columns became category, which reduces memory. The redundant 'alive' column was removed.
- Filtering, sorting and groupby/pivot_table show that women and first-class passengers had much higher survival rates.
- The NumPy vectorised calculation on about 940,000 values was over 200 times faster than the equivalent Python loop, with identical results.
