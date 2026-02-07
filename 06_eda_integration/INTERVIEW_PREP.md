# EDA & Integration Interview Preparation

These questions assess your ability to approach a raw dataset methodically.

## 1. Conceptual Questions

**Q: What are the first 3 things you check when receiving a new dataset?**
**A:**
1.  **Shape & Types**: How much data? What are the column types? (Continuous/Categorical)
2.  **Missing Values**: Are there gaps? Is the missingness random or systemic?
3.  **Duplicates & Unique Identifiers**: Is the primary key actually unique?

**Q: How do you detect outliers?**
**A:**
*   **Visual**: Box Plots (points outside whiskers).
*   **Statistical (Z-Score)**: Data points > 3 standard deviations from the mean.
*   **Statistical (IQR)**: Data points < Q1 - 1.5*IQR or > Q3 + 1.5*IQR.

**Q: Why is a Correlation Matrix important?**
**A:**
*   It identifies **Multicollinearity**: highly correlated independent variables (e.g., "years of experience" and "age"). In some models (like Linear Regression), this destabilizes the coefficients. You might want to drop one of them.

## 2. Coding Scenarios

**Scenario 1: Memory optimization**
*Problem:* Your dataframe is too large for RAM. How do you reduce usage?
*Solution:*
1.  **Downcast types**: Convert `float64` to `float32`, `int64` to `int16` if the range permits.
2.  **Categoricals**: Convert repeated string columns to `category` type.
```python
df['Grade'] = df['Grade'].astype('category')
```

**Scenario 2: Correlation Heatmap**
*Problem:* Visualize correlation.
*Solution:*
```python
import seaborn as sns
import matplotlib.pyplot as plt
corr = df.corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.show()
```

## 3. "Gotchas" (Tricky Points)

*   **Correlation != Causation**: Just because Ice Cream Sales correlate with Shark Attacks (both happen in summer) doesn't mean sharks like ice cream. Be careful with narrative.
*   **Simpson's Paradox**: A trend appears in different groups of data but disappears or reverses when these groups are combined. Always check subgroups!
