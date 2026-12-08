# Data Cleaning & Reporting Automation

An automated Python workflow that ingests messy raw sales order data, performs rule-based data cleaning and standardization, generates structured summary reports (CSV, Excel, Markdown), and exports visual charts.

## Key Features
- **Automated Data Cleaning**:
  - Removes duplicate `Order_ID` records
  - Standardizes inconsistent text casing and trims extra whitespace (`Category`, `Region`, `Order_Status`, `Customer_Email`)
  - Normalizes mixed date formats (`YYYY-MM-DD`, `MM/DD/YYYY`, `YYYY.MM.DD`)
  - Fixes negative quantities and imputes missing numeric/categorical values (`N/A`, blanks)
- **Automated Reporting**:
  - Exports cleaned dataset (`reports/cleaned_orders_data.csv`)
  - Generates category and region summary CSVs (`category_summary_report.csv`, `region_summary_report.csv`)
  - Builds a multi-sheet Excel report (`reports/automated_summary_report.xlsx`) when `openpyxl` is installed
  - Creates a data quality audit summary (`reports/data_quality_summary.md`)
- **Automated Visual Summaries**:
  - `reports/revenue_by_category.png`
  - `reports/revenue_by_region.png`
  - `reports/data_quality_before_after.png`

## Project Structure
```text
data-cleaning-reporting-automation/
├── create_messy_dataset.py               # Script to regenerate messy sample input CSV
├── raw_orders_data.csv                   # Raw dataset with missing, duplicate & inconsistent rows
├── automate_cleaning_and_reporting.py    # End-to-end cleaning, reporting & charting pipeline
├── requirements.txt                      # Python dependencies
└── README.md                             # Project documentation
```

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the automation script:
   ```bash
   python automate_cleaning_and_reporting.py
   ```
3. Check the generated outputs inside the `reports/` folder.
