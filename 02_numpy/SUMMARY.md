# NumPy Summary

This folder contains notebooks for learning NumPy, the core library for numerical computing in Python. It covers array creation, manipulation, operations, and linear algebra.

## 01_array_creation.ipynb
**Operations:**
- **Creation:** Creating arrays from lists (`np.array`), ranges (`np.arange`, `np.linspace`), and filling patterns (`np.zeros`, `np.ones`, `np.full`, `np.eye`).
- **Properties:** Inspecting array shape, size, and data types (`dtype`).
- **Reshaping:** Changing array dimensions with `reshape()`, `flatten()`, and `ravel()`.
- **Stacking:** Combining arrays using `np.vstack` and `np.hstack`.

## 02_indexing_slicing.ipynb
**Operations:**
- **Basic Indexing:** Accessing elements in 1D and 2D arrays using positive and negative indices.
- **Slicing:** Extracting subarrays using the `start:stop:step` syntax.
- **Advanced Selection:** Using boolean masking (`arr[arr > 5]`) to filter data.
- **Subarrays:** Extracting specific rows, columns, or regions from matrices.

## 03_operations_broadcasting.ipynb
**Operations:**
- **Arithmetic:** Performing element-wise addition, subtraction, multiplication, and division.
- **Broadcasting:** Applying operations between arrays of different shapes (e.g., adding a vector to a matrix).
- **Universal Functions:** Using `np.sqrt()`, `np.exp()`, `np.sin()` for element-wise transformations.
- **Aggregation:** Computing sums and means across specific axes (`axis=0`, `axis=1`).
- **Dot Product:** Performing matrix multiplication with `np.dot()` or `@`.

## 04_statistics_linalg.ipynb
**Operations:**
- **Descriptive Stats:** Calculating mean, median, standard deviation, variance, min, and max.
- **Sorting/Ranking:** Using `np.sort()`, `np.argsort()`, and finding unique values with `np.unique()`.
- **Percentiles:** Computing quartiles and percentiles with `np.percentile()`.
- **Random:** Generating random numbers (integers, normal distribution) for simulation.
- **Linear Algebra:** Matrix transposition (`.T`), determinants, and inversions.
