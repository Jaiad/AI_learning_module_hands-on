# EDA & Integration Detailed Explanation

This document explains how to combine the tools learned previously (NumPy, Pandas, Matplotlib) into a cohesive Exploratory Data Analysis (EDA) workflow.

## 1. NumPy & Pandas Integration (`01_numpy_pandas_combo.ipynb`)

While Pandas is great for structure, NumPy is the engine under the hood. Knowing how to switch between them maximizes performance.

### Key Concepts & Operations:

*   **Interoperability:**
    *   **Pandas to NumPy**: `df.values` or `df.to_numpy()` converts a DataFrame into a raw matrix. This is often necessary when passing data to libraries that don't accept DataFrames (like some old SciPy functions or deep learning inputs).
    *   **NumPy to Pandas**: `pd.DataFrame(array, columns=['...'])` wraps raw numbers with meaningful labels.

*   **Vectorization:**
    *   Pandas operations leverage NumPy's C-level optimizations. Avoid Python `for` loops over rows (e.g., `for index, row in df.iterrows()`) whenever possible.
    *   Instead, use whole-column operations: `df['total'] = df['price'] * df['quantity']`. This is thousands of times faster.

## 2. Full EDA Workflow (`02_full_eda_workflow.ipynb`)

EDA is not just making plots; it's a systematic investigation of the data.

### Key Concepts & Operations:

*   **Step 1: Data Identification & Hygiene:**
    *   Understanding column types (numerical vs categorical).
    *   Checking data integrity (nulls, duplicates, impossible values like Age < 0).

*   **Step 2: Univariate Analysis (One variable at a time):**
    *   Analyzing individual columns in isolation.
    *   **Numerical**: Histograms for distribution, Box plots for outliers.
    *   **Categorical**: Count plots (bar charts) to check for class imbalances.

*   **Step 3: Bivariate Analysis (Two variables):**
    *   Correlating variables. Does Y increase when X increases?
    *   **Scatter Plots**: Continuous vs Continuous.
    *   **Box Plots**: Categorical vs Continuous (e.g., Salary distribution by Gender).
    *   **Correlation Matrix**: `.corr()` produces a table of correlation coefficients (-1 to 1). Using a Heatmap to visualize this is a standard industry practice.

*   **Step 4: Multivariate Analysis:**
    *   Using color/hue in scatter plots to introduce a 3rd dimension (e.g., Scatter of Height vs Weight, colored by Gender).
    *   **Pair Plots**: A grid of pairwise scatter plots for the entire dataset.
