# Pandas Summary

This folder contains notebooks for learning Pandas, the primary library for data manipulation and analysis in Python. It covers Series, DataFrames, data cleaning, and complex transformations.

## 01_series_dataframes.ipynb
**Operations:**
- **Data Structures:** Creating Series and DataFrames from lists, dictionaries, and NumPy arrays.
- **Inspection:** Viewing data with `.head()`, `.tail()`, `.info()`, `.describe()`, and `.shape`.
- **Attributes:** Accessing index, columns, and values of DataFrames.
- **IO:** Reading from and writing to CSV/Excel files.

## 02_selection_filtering.ipynb
**Operations:**
- **Column Access:** Selecting single or multiple columns (`df['col']`, `df[['col1', 'col2']]`).
- **Label-based Indexing:** Using `.loc[]` to select rows/columns by label.
- **Integer-based Indexing:** Using `.iloc[]` to select rows/columns by position.
- **Boolean Indexing:** Filtering rows based on conditions (`df[df['age'] > 25]`).
- **Complex Logic:** Combining conditions with `&` (AND), `|` (OR), and using `.isin()`.

## 03_data_cleaning.ipynb
**Operations:**
- **Missing Data:** Detecting missing values (`isnull()`), filling them (`fillna()`), or dropping them (`dropna()`).
- **Duplicates:** Identifying and removing duplicate rows (`duplicated()`, `drop_duplicates()`).
- **Data Types:** Converting column types using `.astype()`.
- **String Operations:** manipulating text data with the `.str` accessor (upper, lower, contains, replace).
- **Filling Strategies:** Using mean/median imputation, forward fill (`ffill`), and backward fill (`bfill`).

## 04_groupby_merge_pivot.ipynb
**Operations:**
- **Grouping:** Splitting data into groups with `groupby()` and applying functions (`mean`, `sum`, `count`).
- **Advanced Aggregation:** Using `.agg()` for multiple statistics and `.transform()` for group-wise broadcasting.
- **Merging:** Joining DataFrames with `merge()` (inner, left, outer, right joins).
- **Concatenation:** Stacking DataFrames vertically or horizontally with `concat()`.
- **Pivoting:** Reshaping data for summary reports using `pivot_table()`.
