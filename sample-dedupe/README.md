# Coding Problem: Sample Record Deduplication

## Background & Business Context

In market research and survey administration, we frequently conduct multi-mode studies to reach respondents through different channels—such as **CATI** (Computer-Assisted Telephone Interviewing / phone calls) and **TTW** (Text-to-Web / SMS invitations).

To optimize outreach and prevent dialing respondents who are already participating in a text survey, we must **deduplicate our phone lists**. Before calling respondents in a CATI study, we need to cross-reference their contact numbers against any active TTW studies and exclude any matching records.

---

## The Challenge

You are provided with two CSV files containing sample records:

- **`CATI_scrubbed.csv`**: The primary phone call dataset (Study 1).
- **`TTW_scrubbed.csv`**: The reference Text-to-Web dataset (Study 2).

Your task is to write a Python script that reads both datasets, identifies any records in the CATI study whose phone number exists anywhere in the TTW study, and exports a cleaned, deduplicated CATI dataset.

---

## Requirements

1. **Language:** Write your solution in Python 3.
2. **Dependencies & Environment:** You may write your script using Python standard libraries or third-party packages (e.g., `pandas`, `duckdb`). If you use external packages, please provide a `pyproject.toml` (Poetry), `requirements.txt`, or standard dependency file so we can install your environment.
3. **Phone Matching Logic:**
   - A respondent in `CATI_scrubbed.csv` is considered a duplicate if any of their phone numbers (`Cell` or `Landline`) match any phone number (`Cell` or `Landline`) present in `TTW_scrubbed.csv`.
4. **Output File:**
   - Export the cleaned CATI records to a new CSV file named `CATI_deduped.csv`.
   - The output CSV must retain the original headers and column structure of the CATI file.
5. **Summary & Logging:**
   - Your script should log or print a summary when execution finishes, including:
     - Total record count in the original `CATI_scrubbed.csv` file.
     - Total number of duplicate records identified and removed.
     - Final record count in `CATI_deduped.csv`.

---

## Deliverables

Place your completed code and documentation in this folder (`sample-dedupe/`):

1. **`dedupe.py`**: Your Python script containing the deduplication logic.
2. **`requirements.txt` or `pyproject.toml`**: (If applicable) Any external dependencies needed to run your script (e.g., `pandas`, `duckdb`).
3. **`README.md`**: Update this file or include brief notes at the bottom with instructions on how to run your script and any assumptions you made.

---

## What We Look For

- **Accuracy:** Did your script catch all duplicate phone matches between the two studies?
- **Code Clarity & Documentation:** Is your code well-structured, readable, and self-documenting?
- **Performance & Efficiency:** How cleanly does your logic handle loading and searching across large datasets (~100k rows)?

---

## Assumptions

1. Dedupe.py and the csv files will be located in the same folder.
2. Python 3 and external dependencies (Duckdb) are properly installed.
3. Cell and Landline are the only relevant columns, the script is not expected to deduplicate other datasets/types.
4. Phone numbers will always be formatted as #############.
5. The script will be expected to operate on large datasets.
6. SQL query injections are not a concern.

## Operation Instructions

- **Terminal/Command Prompt:** 
  - Navigate to the folder where Dedupe.py is located.
  - Type 'python dedupe.py' into the cli
  - Hit 'Enter'
        
- **IDE:**
  - Open the sample-dedupe folder.
  - Select dedupe.py.
  - Click 'Run'.