# OS Module Summary

This folder contains notebooks demonstrating how to interact with the operating system using Python's `os` module. It covers file manipulation, directory traversal, and environment management.

## 01_file_operations.ipynb
**Operations:**
- **File Existence:** Using `os.path.exists()` and `os.path.isfile()` to check for files.
- **Reading/Writing:** Using `open()` with modes 'w' (write), 'r' (read), and 'a' (append).
- **Context Managers:** Using the `with` statement for safe file handling.
- **File Content:** Reading entire content with `.read()`, lines with `.readlines()`, and writing lists with `.writelines()`.
- **File Metadata:** Getting file size using `os.path.getsize()`.
- **Error Handling:** Using `try...except FileNotFoundError` for robust file access.

## 02_directory_paths.ipynb
**Operations:**
- **Current Directory:** Getting the current working directory with `os.getcwd()`.
- **Creating Directories:** Using `os.mkdir()` for single and `os.makedirs()` for nested directories.
- **Listing Contents:** Using `os.listdir()` to see directory entries.
- **Path Manipulation:** Joining paths with `os.path.join()`, splitting extensions with `os.path.splitext()`.
- **Path Components:** Extracting filenames via `os.path.basename()` and directories via `os.path.dirname()`.
- **Absolute Paths:** Converting relative paths using `os.path.abspath()`.
- **Checks:** Verifying if a path is a directory with `os.path.isdir()`.

## 03_system_environment.ipynb
**Operations:**
- **Environment Variables:** Accessing variables via `os.environ` and `os.getenv()`. Setting new variables.
- **System Info:** Getting the OS name (`os.name`) and CPU count (`os.cpu_count()`).
- **Process Info:** Retrieving the current process ID with `os.getpid()`.
- **File Management:** Renaming files with `os.rename()` and deleting files with `os.remove()`.
- **Directory Cleanup:** removing empty directories with `os.rmdir()`.
- **Utilities:** Searching environment variables and safe deletion patterns.
