# Resume Matcher AI

Generates repeatable synthetic data for a resume-to-job matching project.

## Setup (Windows)

1. Create the environment and install:
   ```
   python -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   ```
2. Generate the data:
   ```
   .venv\Scripts\python -m src.matcher.data_gen
   ```
3. Run the test:
   ```
   .venv\Scripts\python -m pytest
   ```
