# Capstone Projects Detailed Explanation

This module contains complete projects that simulate real-world data science tasks. These explanations outline the goals and techniques used in each project.

## 1. Data Cleaning Project (`project_data_cleaning.ipynb`)

In professional environments, data is rarely clean. It comes from scraped websites, legacy systems, or manual entry, often rife with errors.

### Key Concepts & Operations:

*   **Inconsistent Formatting:**
    *   Cleaning strings (e.g., "$1,200.00" -> 1200.00). Removing currency symbols, converting types.
    *   Standardizing text (e.g., "NY", "n.y.", "New York" -> all mapped to "NY").

*   **Handling Dates:**
    *   Parsing different formats ("12-01-2020", "Jan 12 2020") into a standard `datetime` object using `pd.to_datetime`. This allows for time-based calculations (e.g., "days since last purchase").

*   **Logic-Based Cleaning:**
    *   Filling missing values based on logic, not just averages. (e.g., If 'Country' is missing but 'City' is 'Paris', fill 'Country' as 'France').
    *   Validating constraints (e.g., End Date cannot be before Start Date).

## 2. Titanic EDA Project (`project_titanic_eda.ipynb`)

The "Hello World" of data science. This project focuses on finding signals in data that predict an outcome (Survival).

### Key Concepts & Operations:

*   **Feature Engineering:**
    *   Creating *new* information from existing data.
    *   *Example*: The dataset gives 'SibSp' (Siblings/Spouses) and 'Parch' (Parents/Children). We combine them to create a new feature `FamilySize`. Often, `FamilySize` correlates better with survival than the individual columns.
    *   *Example*: Extracting 'Title' (Mr, Mrs, Dr) from the 'Name' column to approximate social status.

*   **Multivariate Insight:**
    *   We don't just look at "Age". We look at "Age distribution *within* each Class".
    *   We discover insights like: "Women survived more than Men" and "Rich people survived more than Poor people", but also nuanced interactions like "Rich women survived most, while poor men survived least."

*   **Storytelling:**
    *   The goal is not just code, but a narrative. The notebook should walk a reader through the logic: "We suspected Class mattered, so we plotted it, and here is the result..."
