# Scikit-Learn & Stats Interview Preparation

This is a critical section for ML Engineering roles. Questions bridge theory and implementation.

## 1. Conceptual Questions

**Q: Why do we normalize/scale data (StandardScaler/MinMaxScaler)?**
**A:**
*   Many algorithms (SVM, K-Means, KNN) rely on Euclidean distance. If one feature is "Salary" (100,000 range) and another is "Age" (100 range), Salary will dominate the distance calculation purely due to scale, rendering Age irrelevant.
*   Gradient Descent converges much faster on scaled data.

**Q: What is the difference between Label Encoding and One-Hot Encoding?**
**A:**
*   **Label Encoding**: Converts categories to 0, 1, 2. *Risk:* The model might infer `2 > 1`, implying an order that doesn't exist (e.g., Cat > Dog).
*   **One-Hot**: Creates new binary columns. *Benefit:* Removes ordinality assumptions. *Downside:* Can create massive sparse matrices if cardinality is high (Curse of Dimensionality).

**Q: Explain the Bias-Variance Tradeoff.**
**A:**
*   **Bias (Underfitting)**: The model is too simple (e.g., linear line for curved data). High error on training and test sets.
*   **Variance (Overfitting)**: The model is too complex and memorizes noise. Low training error, high test error.
*   *Goal:* Find the sweet spot (minimum total error).

## 2. Coding Scenarios

**Scenario 1: Splitting Data**
*Problem:* Prepare X and y arrays for training with a valid random split.
*Solution:*
```python
from sklearn.model_selection import train_test_split
# random_state ensures reproducibility
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

**Scenario 2: Handling Categorical Data**
*Problem:* You have a column 'Color' ['Red', 'Blue', 'Red']. Encode it.
*Solution:*
```python
import pandas as pd
# Pandas approach (Easiest for quick analysis)
df_encoded = pd.get_dummies(df, columns=['Color'])

# Sklearn approach (Better for pipelines)
from sklearn.preprocessing import OneHotEncoder
enc = OneHotEncoder()
enc.fit_transform(df[['Color']])
```

## 3. "Gotchas" (Tricky Points)

*   **Data Leakage**: Crucial concept. Never fit your Scaler or Imputer on the *whole* dataset.
    *   *Correct:* `scaler.fit(X_train)`, then `scaler.transform(X_train)` and `scaler.transform(X_test)`.
    *   *Wrong:* `scaler.fit(X_all)`. This creates a leak where information from the test set (like its mean) leaks into the training process.
