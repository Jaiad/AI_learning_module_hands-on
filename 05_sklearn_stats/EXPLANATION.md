# Scikit-Learn (Stats) Detailed Explanation

This document provides an elaborated explanation of the operations covered in the Statistics and Scikit-Learn notebooks. This module bridges the gap between raw data analysis and machine learning preparation.

## 1. Descriptive Statistics (`01_descriptive_stats.ipynb`)

Descriptive statistics summarize and describe the features of a specific dataset.

### Key Concepts & Operations:

*   **Central Tendency (Where is the "center"?):**
    *   **Mean**: Average value. Sensitive to outliers.
    *   **Median**: Middle value. Robust to outliers (better for salary or house price data).
    *   **Mode**: Most frequent value.

*   **Dispersion (How spread out is it?):**
    *   **Variance**: Average squared deviation from the mean.
    *   **Standard Deviation (`std`)**: Square root of variance. Tells you how much typical data points differ from the mean.
    *   **Range**: Max - Min.

*   **Shape:**
    *   **Skewness**: Is the data leaning to one side? (e.g., Right skew = long tail on the right).
    *   **Kurtosis**: How "peaked" is the distribution? (Heavy tails vs. light tails).

## 2. Preprocessing (`02_preprocessing.ipynb`)

Machine Learning algorithms are sensitive to the scale and quality of data. "Garbage in, Garbage out."

### Key Concepts & Operations:

*   **Feature Scaling:**
    *   **StandardScaler (Z-score normalization)**: Transforms data to have Mean = 0 and Std Dev = 1. Essential for algorithms based on distance (KNN, SVM, K-Means) or gradients (Neural Nets).
    *   **MinMaxScaler**: Compresses data into a fixed range, usually [0, 1].

*   **Handling Outliers:**
    *   Scaling techniques like `RobustScaler` use the median and IQR, so extreme outliers don't distort the scale for the rest of the data.

## 3. Encoding & Splitting (`03_encoding_splitting.ipynb`)

Computers understand numbers, not text. We must convert categorical data and prepare valid testing strategies.

### Key Concepts & Operations:

*   **Categorical Encoding:**
    *   **Label Encoding**: Assigns an integer to each category (e.g., Red=0, Blue=1, Green=2). *Warning*: Models might misinterpret this as an order (Green > Red), which is wrong for nominal data.
    *   **One-Hot Encoding**: Creates binary columns for each category (e.g., Is_Red, Is_Blue). This is the safe standard for nominal data, though it increases dimensionality.

*   **Train/Test Split (`train_test_split`):**
    *   **The Golden Rule**: Never train on the data you test on.
    *   This function randomly splits your dataset (typically 80/20 or 70/30).
    *   **`random_state`**: Setting this ensures the split is reproducible (you get the same "random" split every time you run the code).
