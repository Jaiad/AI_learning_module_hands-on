# Pandas Module Detailed Explanation

This document provides an elaborated explanation of the operations covered in the Pandas module notebooks. Pandas is built on top of NumPy and provides high-level data structures (DataFrames) designed for practical data analysis.

## 1. Series & DataFrames (`01_series_dataframes.ipynb`)

The two primary objects in the Pandas world.

### Key Concepts & Operations:

*   **Series:**
    *   A 1D labeled array. Think of it as a single column of data with an explicit index (labels) rather than just 0, 1, 2...
    *   Useful for handling time series or single feature vectors.

*   **DataFrame:**
    *   A 2D table with labeled axes (rows and columns). Like a programmatic Excel spreadsheet.
    *   **Attributes**: 
        *   `.index`: Row labels.
        *   `.columns`: Column names.
        *   `.shape`: (rows, cols) tuple.
        *   `.dtypes`: Data types of each column (e.g., int, float, object/string).

*   **Inspection:**
    *   `.head(n)` / `.tail(n)`: View the first/last n rows.
    *   `.info()`: Crucial summary—shows non-null counts and data types.
    *   `.describe()`: Statistical summary of numerical columns (mean, std, min, max, quartiles).

## 2. Selection & Filtering (`02_selection_filtering.ipynb`)

Extracting the specific data you need is one of the most common tasks.

### Key Concepts & Operations:

*   **Column Selection:**
    *   `df['col_name']`: Returns a Series.
    *   `df[['col1', 'col2']]`: Returns a new DataFrame with just those columns.

*   **Explicit Label Indexing (`.loc`):**
    *   Selects data by *label* (name).
    *   `df.loc[row_label, col_label]`.
    *   inclusive of both start and stop endpoints when slicing.

*   **Integer Position Indexing (`.iloc`):**
    *   Selects data by *integer position* (0-based index), regardless of the index labels.
    *   `df.iloc[0:5, 0]` (First 5 rows, first column).
    *   exclusive of the stop endpoint (standard Python behavior).

*   **Conditional (Boolean) Filtering:**
    *   `df[df['age'] > 30]`: Returns rows where age is over 30.
    *   **Compound Logic**: Use bitwise operators: `&` (and), `|` (or), `~` (not). Parentheses are mandatory: `(df['A'] > 1) & (df['B'] < 5)`.

## 3. Data Cleaning (`03_data_cleaning.ipynb`)

Real-world data is messy. Cleaning it is 80% of data science.

### Key Concepts & Operations:

*   **Handling Missing Data (Nulls/NaNs):**
    *   `.isnull().sum()`: Counts missing values per column.
    *   `.dropna()`: Removes rows (or columns) with any missing data. Good if you have lots of data; dangerous if data is scarce.
    *   `.fillna(value)`: Replaces missing data. Common strategies: fill with 0, fill with the mean/median of the column.

*   **Duplicates:**
    *   `.duplicated()`: Returns boolean Series marking duplicates.
    *   `.drop_duplicates()`: Removes duplicate rows, keeping only the first occurrence.

*   **String Manipulation (`.str` accessor):**
    *   Pandas allows vectorized string operations via `.str`.
    *   Examples: `df['email'].str.lower()`, `df['name'].str.contains('Smith')`.

## 4. GroupBy, Merge & Pivot (`04_groupby_merge_pivot.ipynb`)

Advanced transformation techniques to reshape and summarize data.

### Key Concepts & Operations:

*   **GroupBy (`Split-Apply-Combine`):**
    *   `df.groupby('category')`: Splits data into groups.
    *   `.mean()`, `.sum()`: Applies a function to each group independently.
    *   *Example*: Calculate the average salary by department.

*   **Merging (SQL-style Joins):**
    *   `pd.merge(df1, df2, on='key')`: combines datasets based on a common column.
    *   **Types**:
        *   `inner`: Keep only keys present in both.
        *   `left`: Keep all keys from left DF, match right where possible (fill NaN otherwise).
        *   `outer`: Keep all keys from both.

*   **Pivot Tables:**
    *   `pd.pivot_table()`: Creates a spreadsheet-style pivot table.
    *   Useful for cross-tabulation (e.g., rows=Date, cols=Region, values=Sales).
