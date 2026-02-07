# Capstone & Project Interview Preparation

In interviews, you will often be asked to "Walk me through a project." This file helps you structure those answers.

## 1. The STAR Method (Situation, Task, Action, Result)

When asked about your Titanic or Data Cleaning project, answer using this structure:

*   **Situation**: "I had a raw dataset containing passenger information with significant missing values and mixed data types."
*   **Task**: "My goal was to clean the data and build an EDA report to identify key survival factors."
*   **Action**: "I engineered a 'FamilySize' feature by combining siblings and parents. I used median imputation for Age based on the passenger's Title (Mr vs Master) rather than a global mean, which improved accuracy."
*   **Result**: "I discovered that while women generally survived, class was a modifier—3rd class women had lower survival rates than 1st class men."

## 2. Project-Specific Questions

**Q: In your data cleaning project, how did you handle inconsistent text?**
**A:** "I used Regex (Regular Expressions) to identify patterns and standard Python string methods (`.strip()`, `.lower()`) to normalize the case. For categorical merges, I created a mapping dictionary to align variations like 'USA' and 'United States'."

**Q: In the Titanic project, why did you create new features?**
**A:** "Raw data often doesn't hold the signal explicitly. 'Cabin Number' is noisy, but 'Cabin Deck' (extracted letter) indicates location on the ship, which is a proxy for how quickly they could reach lifeboats. Feature engineering converts noise into signal."

## 3. General Behavioral/Project Questions

**Q: Tell me about a time you found a surprising insight in data.**
*   *Tip:* Refer to the multivariate analysis. Example: "I initially thought Age was linear with survival, but a violin plot showed that very young children (regardless of class) had a spike in survival, overriding the general trend."

**Q: How do you handle a dataset that is messy?**
*   *Tip:* "I start with an audit: checking % missing, unique value counts, and type mismatches. I document every cleaning step so the pipeline is reproducible. I prioritize logic-based cleaning (e.g., using other columns to infer missing data) over blind imputation."
