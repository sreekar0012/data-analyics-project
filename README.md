# Transport Data Analytics & Smart Insights System (Andhra Pradesh)

A comprehensive data analytics project developed as part of an internship-level program following standard Codec Technologies practices.

## Overview
This repository contains end-to-end data pipelines for exploring, cleaning, and modeling transport accident data to glean actionable smart insights. The project architecture is structured into clearly separated modules for raw/processed data, analysis scripts, SQL database integrations, PowerBI dashboard strategies, and predictive machine learning.

## Setup Instructions

1. **Install dependencies:**
   Ensure Python 3.9+ is installed. Run the following command in the project root:
   ```bash
   pip install -r requirements.txt
   ```

2. **Data Cleaning:**
   Execution takes place in `src/01_data_cleaning.py`. This script can be run straight from the command line or executed visually frame-by-frame via VS Code's Interactive Window standard.
   ```bash
   python src/01_data_cleaning.py
   ```

3. **Analysis & Engineering:**
   Proceed to `src/02_eda_and_feature_engineering.py`. This step outputs charts and graphs while generating insightful new dimensions (e.g., Age Groups, Time Categories).

4. **SQL Integration:**
   Run `src/03_sql_integration.py` to seed a database mapping. You can set the target to MySQL, or rely on the included SQLite engine for pure local execution without extra installation steps.

5. **Dashboarding:**
   Check out `dashboard/PowerBI_Architecture_and_Steps.md` for full steps on mapping this data visually into Power BI KPI cards.

6. **Machine Learning:**
   Execute `src/04_machine_learning.py` for predictive modelling classifying accident severity based on the synthesized features.

## Authors
- Advanced Agentic Coding
