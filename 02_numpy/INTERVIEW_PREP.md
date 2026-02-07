# NumPy Interview Preparation

NumPy is a favorite topic in data science interviews because it tests your understanding of vectorization and efficient computing.

## 1. Conceptual Questions

**Q: Why is NumPy faster than standard Python lists?**
**A:**
1.  **Contiguous Memory**: NumPy arrays are stored in continuous memory blocks, unlike lists which act as pointers to scattered objects. This allows for efficient cache utilization.
2.  **Type Homogeneity**: All elements are the same type, removing the overhead of type-checking during iteration.
3.  **Vectorization**: Operations are implemented in C, avoiding the interpreted loop overhead of Python.

**Q: Explain Broadcasting in NumPy.**
**A:** Broadcasting is the mechanism that allows NumPy to perform operations on arrays of different shapes. The smaller array is virtually "stretched" or repeated to match the shape of the larger array.
*Rule:* Dimensions are compatible if they are equal or one of them is 1.

**Q: What is the difference between specific Copy and View?**
**A:**
*   **View**: A new array object that looks at the *same data* as the original. Modifying the view modifies the original. Slicing usually creates a view.
*   **Copy**: A complete physical duplicate of the data. Modifying the copy implies no change to the original. `arr.copy()` creates this.

## 2. Coding Scenarios

**Scenario 1: Filtering**
*Problem:* Replace all odd numbers in an array with -1.
*Solution:*
```python
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
arr[arr % 2 == 1] = -1
# Result: [-1, 2, -1, 4, -1]
```

**Scenario 2: Reshaping vs. Resizing**
*Problem:* You have a 1D array of 12 elements. Convert it into a 3x4 matrix.
*Solution:*
```python
arr = np.arange(12)
matrix = arr.reshape(3, 4)
```

## 3. "Gotchas" (Tricky Points)

*   **`np.nan` logic**: `np.nan` (Not a Number) is a float. If you put `np.nan` into an integer array, it will crash or cast weirdly. Always ensure your array is float if it needs to contain NaNs.
*   **Axis confusion**: Removing rows is `axis=0`, removing columns is `axis=1`. But when calculating the *mean*, `mean(axis=0)` collapses the rows to give you a mean *per column*. Think of `axis` as "the dimension to collapse/process along".
