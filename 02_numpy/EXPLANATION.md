# NumPy Module Detailed Explanation

This document provides an elaborated explanation of the operations covered in the NumPy module notebooks. NumPy is the bedrock of scientific computing in Python, providing high-performance multidimensional array objects.

## 1. Array Creation (`01_array_creation.ipynb`)

The `ndarray` (N-dimensional array) is NumPy's core structure. It is strictly typed (all elements must be the same type) for performance.

### Key Concepts & Operations:

*   **From Python Structures:**
    *   `np.array(list)`: Converts Python lists to NumPy arrays.
    *   **Data Types (`dtype`)**: NumPy automatically infers types (e.g., `int64`, `float64`), but you can force specific types (e.g., `dtype='float32'`) to save memory.

*   **Generated Arrays:**
    *   `np.zeros(shape)` / `np.ones(shape)`: Creates arrays filled with 0s or 1s. Useful for initialization.
    *   `np.arange(start, stop, step)`: Like Python's `range()` but returns an array and handles floats.
    *   `np.linspace(start, stop, num)`: Generates `num` evenly spaced points between a start and stop value. Essential for plotting (e.g., creating an x-axis).

*   **Reshaping & Stacking:**
    *   `reshape(new_shape)`: Changes dimensions without changing data. Total elements must remain constant (e.g., 10 elements cannot become a 3x3 matrix).
    *   `vstack` (Vertical Stack) & `hstack` (Horizontal Stack): key for combining datasets (e.g., adding new rows or new feature columns).

## 2. Indexing & Slicing (`02_indexing_slicing.ipynb`)

NumPy offers significantly more powerful indexing capabilities than standard Python lists.

### Key Concepts & Operations:

*   **Slicing (`start:stop:step`):**
    *   Works similarly to lists but in multiple dimensions: `array[row_slice, col_slice]`.
    *   **Views vs. Copies**: **Critical Note**: Slicing a NumPy array returns a *view* (reference) of the original data, not a copy. Modifying the slice changes the original array! Use `.copy()` to avoid this.

*   **Boolean/Mask Indexing:**
    *   Ideally suited for filtering. You can pass a condition like `arr > 5`. This creates a boolean mask (True/False array).
    *   Passing this mask to the array `arr[arr > 5]` returns only the elements where the condition is True.

## 3. Operations & Broadcasting (`03_operations_broadcasting.ipynb`)

NumPy's true power lies in vectorized operations—applying operations to whole arrays at once without writing loops.

### Key Concepts & Operations:

*   **Element-wise Arithmetic:**
    *   `arr1 + arr2`, `arr1 * arr2`: Operations happen element-by-element. Arrays must usually be the same shape.

*   **Broadcasting:**
    *   The "magic" that allows NumPy to compute operations between arrays of *different* shapes.
    *   *Example*: Adding a scalar (5) to a matrix adds 5 to *every* element.
    *   *Example*: Adding a 1D vector to a 2D matrix will automatically "stretch" the vector across the matrix rows or columns if dimensions match.

*   **Universal Functions (ufuncs):**
    *   `np.sin()`, `np.exp()`, `np.sqrt()`: These are optimized C-level functions that operate on every element of an array instantly.

*   **Aggregations:**
    *   `sum()`, `mean()`, `max()`: Can be applied to the whole array or specific axes.
    *   `axis=0`: Perform operation "down" the columns (e.g., mean of each feature).
    *   `axis=1`: Perform operation "across" the rows (e.g., sum of each sample).

## 4. Statistics & Linear Algebra (`04_statistics_linalg.ipynb`)

NumPy implements standard computational linear algebra routines.

### Key Concepts & Operations:

*   **Descriptive Stats:**
    *   Standard deviation (`std`) and variance (`var`) measure the spread of data.
    *   Percentiles (`np.percentile`) are crucial for understanding data distribution (e.g., discovering the median or checking for outliers).

*   **Linear Algebra:**
    *   **Dot Product (`np.dot` or `@`)**: Matrix multiplication. Fundamental for Neural Networks and many ML algorithms.
    *   **Transposition (`.T`)**: Flips rows and columns.
    *   **Sorting**: `np.sort()` sorts values. `np.argsort()` returns the *indices* that would sort the array, which is often more useful for data ranking tasks.
