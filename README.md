# Crypto Exchange News Discovery Script

This Python script is a template designed to help you discover potential data sources for operational risk incidents related to cryptocurrency exchanges. It automates the process of searching Google News for relevant articles and organizes the results into a CSV file for easy review.

**Disclaimer:** This is not a fully autonomous scraper. It is a tool to assist with manual data collection. You are responsible for reviewing the discovered articles, verifying the information, and manually entering the data into your dataset.

## Features

-   Searches Google News for a specific exchange combined with a list of keywords (e.g., "fine", "hack", "lawsuit").
-   Extracts the article title, URL, and a text snippet for each result.
-   Saves all discovered leads into a single CSV file (`discovered_leads.csv`).
-   The output CSV can be easily imported into Google Sheets or Excel for analysis.

## Setup Instructions

### 1. Prerequisites

You must have Python 3 installed on your system.

### 2. Install Required Libraries

This script depends on the `requests` and `BeautifulSoup4` libraries. You can install them using pip:

```bash
pip install requests beautifulsoup4
```

## How to Run the Script

1.  Save the script as `scraper_template.py`.
2.  Open your terminal or command prompt.
3.  Navigate to the directory where you saved the file.
4.  Run the script by providing the name of the cryptocurrency exchange you want to research as a command-line argument. **Make sure to put the name in quotes if it contains spaces.**

**Example Usage:**

```bash
# Search for news about Coinbase
python scraper_template.py "Coinbase"

# Search for news about Kraken
python scraper_template.py "Kraken"
```

The script will print its progress in the terminal and, once finished, will create a file named `discovered_leads.csv` in the same directory.

## Using the Output Data

The generated `discovered_leads.csv` file will have the following columns:

-   `search_query`: The exact term used for the search (e.g., "Coinbase regulatory fine").
-   `title`: The title of the discovered news article.
-   `url`: A direct link to the article.
-   `snippet`: A short text description from the search result.

### How to Import into Google Sheets

1.  Open a new or existing Google Sheet.
2.  Go to `File` -> `Import`.
3.  Select the `Upload` tab and choose the `discovered_leads.csv` file from your computer.
4.  In the import settings window:
    -   **Import location:** "Create new sheet" or "Replace current sheet".
    -   **Separator type:** "Detect automatically" or "Comma".
5.  Click **"Import data"**.

You can now use Google Sheets to filter, sort, and review the links to find the specific data points you need for your research project.
