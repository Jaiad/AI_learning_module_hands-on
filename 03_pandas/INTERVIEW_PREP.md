# Pandas Interview Preparation

Pandas questions often focus on data manipulation, cleaning strategies, and efficiency (avoiding loops).

## 1. Conceptual Questions

**Q: What is the difference between `.loc` and `.iloc`?**
**A:**
*   **`.loc`**: Label-based. You use the actual names of the index or columns (e.g., `df.loc['row_name', 'col_name']`). Range is *inclusive*.
*   **`.iloc`**: Integer-based. You use the 0-based position (e.g., `df.iloc[0, 2]`). Range is *exclusive* of the end (like Python lists).

**Q: How do you handle missing values? What are the trade-offs?**
**A:**
*   **Dropping (`dropna`)**: Easy, but you lose data. Bad if the dataset is small.
*   **Mean/Median Imputation**: Preserves data size but reduces variance and can introduce bias.
*   **Forward/Backward Fill**: Good for time-series data where the next value is likely related to the previous one.

**Q: Explain "Group By" mechanics.**
**A:** It follows the **Split-Apply-Combine** strategy:
1.  **Split** the data into chunks based on a key.
2.  **Apply** a function (sum, mean, etc.) to each chunk independently.
3.  **Combine** the results back into a single DataFrame/Series.

## 2. Coding Scenarios

**Scenario 1: DateTime Conversion**
*Problem:* You loaded a CSV and the 'Date' column is a string object to save memory or sort correctly. How do you fix it?
*Solution:*
```python
df['Date'] = pd.to_datetime(df['Date'])
# Now you can do: df['Date'].dt.month
```

**Scenario 2: Conditional Column Creation**
*Problem:* Create a new column 'Status'. If 'Age' > 18, Status is 'Adult', else 'Minor'.
*Solution:*
```python
import numpy as np
df['Status'] = np.where(df['Age'] > 18, 'Adult', 'Minor')
# OR use apply (slower but more flexible):
# df['Status'] = df['Age'].apply(lambda x: 'Adult' if x > 18 else 'Minor')
```

## 3. "Gotchas" (Tricky Points)

*   **SettingWithCopyWarning**: If you see this, you are likely modifying a slice of a dataframe (a temporary view) and Pandas isn't sure if you want to modify the original.
    *   *Bad:* `df[df['A'] > 5]['B'] = 10`
    *   *Good:* `df.loc[df['A'] > 5, 'B'] = 10`
*   **In-place operations**: Many Pandas functions return a *new* object by default. If you do `df.dropna()`, nothing changes in `df` unless you assign it back `df = df.dropna()` or use `inplace=True`.
