
# BeautifulSoup Web Sourcing – Library Management System

## Project Description
This project uses Python BeautifulSoup routines to extract structural tables containing national library information from a public web portal.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- Pandas
- Pytest
- Logging

## Project Features
1. Connects to a public website.
2. Extracts HTML structural tables.
3. Parses table headers and rows using BeautifulSoup.
4. Converts extracted information into Pandas DataFrames.
5. Saves extracted tables as CSV files.
6. Handles website connection errors.
7. Logs errors for troubleshooting.
8. Includes automated tests.

## Error Handling and Logging
The application uses try-except blocks to handle website connection failures, missing tables, and unexpected scraping errors.

The logging module records errors in `scraper_errors.log`.

## Input Validation
- Checks HTTP response status.
- Checks whether structural tables are available.
- Skips unusable tables.
- Checks whether extracted table rows match the header structure.

## Project Files
- `library_scraper.py` – Main web scraping program.
- `test_library_scraper.py` – Automated test cases.
- `README.md` – Project documentation.
- `library_table_1.csv` – Extracted library information (generated).
- `scraper_errors.log` – Error log (generated when errors occur).

## How to Install Libraries

```bash
python -m pip install requests beautifulsoup4 pandas pytest
```

## How to Run

```bash
python library_scraper.py
```

## How to Run Tests

```bash
python -m pytest -v
```

## Design Notes
Requests is used to retrieve webpage content. BeautifulSoup identifies and extracts HTML tables. Pandas organizes the extracted data and saves it in CSV format.

Exception handling and logging improve reliability by recording errors instead of allowing unexpected failures to terminate the program.

Pytest is used to verify successful extraction, missing-table handling, and website connection errors.

## Outcome
Successfully developed a BeautifulSoup-based web sourcing application that extracts structural library tables from a public website and stores the information in CSV files.
