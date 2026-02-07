# OS Module Interview Preparation

This document focuses on potential interview questions and scenarios related to file system manipulation in Python.

## 1. Conceptual Questions

**Q: Why is it recommended to use the `with` statement when opening files?**
**A:** The `with` statement acts as a context manager. It ensures that the file is properly closed after the block of code is executed, even if an exception occurs during the process. This prevents resource leaks where file handles remain open unnecessarily.

**Q: What is the difference between `os.path` and `pathlib`?**
**A:** `os.path` processes paths as strings. `pathlib` (introduced in Python 3.4) offers an object-oriented approach where paths are objects with methods (e.g., `path.exists()`, `path.user_home()`). While `os` is the traditional way, `pathlib` is often considered more modern and readable. However, understanding `os` is critical for legacy codebases.

**Q: How do you handle file paths that work on both Windows and Linux?**
**A:** Never hardcode directory separators (like `\` or `/`). Always use `os.path.join()` or `pathlib`. These libraries automatically use the correct separator for the operating system the code is running on.

## 2. Coding Scenarios

**Scenario 1: Safe File Reading**
*Problem:* Write a function that reads a file and returns its content. It should handle the case where the file doesn't exist gracefully.
*Solution:*
```python
import os

def safe_read(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File {filepath} not found.")
        return None
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except Exception as e:
        print(f"An error occurred: {e}")
```

**Scenario 2: Listing specific files**
*Problem:* List all `.txt` files in a directory.
*Solution:*
```python
import os
files = [f for f in os.listdir('.') if f.endswith('.txt')]
```

## 3. "Gotchas" (Tricky Points)

*   **`w` mode dangers**: Opening a file in `'w'` mode wipes it clean immediately. If you just wanted to add a line, you've lost all your data. Use `'a'` (append) instead.
*   **Relative Paths**: Running a script from a different directory than where it lives can break relative paths (e.g., `./data/file.csv`). It's often safer to construct absolute paths using `__file__` or `os.getcwd()` if you know the relative structure is fixed.
