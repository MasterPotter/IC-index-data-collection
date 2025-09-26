import requests
from bs4 import BeautifulSoup
import csv
import sys
import time
from urllib.parse import quote_plus

# --- SCRIPT CONFIGURATION ---

# Define the types of incidents to search for.
# The script will combine these with the exchange name.
SEARCH_QUERIES = [
    "regulatory fine",
    "lawsuit",
    "security breach",
    "hack",
    "platform outage",
    "insolvency",
    "delisting",
    "sec investigation"
]

# The output file where potential leads will be saved.
OUTPUT_CSV_FILE = 'discovered_leads.csv'

# Set a User-Agent to mimic a real browser visit. This is important.
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36'
}

def search_google_news(query):
    """
    Performs a Google News search for a given query and returns the HTML content.
    """
    # quote_plus handles spaces and special characters in the query for the URL
    search_url = f"https://www.google.com/search?q={quote_plus(query)}&tbm=nws"
    
    print(f"  > Searching for: '{query}'...")
    
    try:
        response = requests.get(search_url, headers=HEADERS)
        # Raise an exception if the request was not successful (e.g., 404, 500)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"  ! Error fetching search results: {e}")
        return None

def parse_search_results(html_content):
    """
    Parses the HTML of a Google search results page to extract article information.
    
    NOTE: This function is fragile and may break if Google changes its page layout.
    The class names 'SoaBEf' and 'n0jPhd' are what Google currently uses for search result containers.
    This may need updating in the future.
    """
    if not html_content:
        return []
        
    soup = BeautifulSoup(html_content, 'html.parser')
    leads = []
    
    # Find all the container divs for each search result
    # The class 'SoaBEf' is a common container for news results.
    search_results = soup.find_all('div', class_='SoaBEf')
    
    for result in search_results:
        title_element = result.find('div', class_='n0jPhd')
        link_element = result.find('a')
        snippet_element = result.find('div', class_='GI74Re') # Element for the text snippet
        
        title = title_element.get_text(strip=True) if title_element else "No Title Found"
        url = link_element['href'] if link_element else "No URL Found"
        snippet = snippet_element.get_text(strip=True) if snippet_element else "No Snippet Found"

        # Basic filtering to avoid irrelevant links
        if url.startswith("http"):
            leads.append({
                'title': title,
                'url': url,
                'snippet': snippet
            })
            
    return leads

def main():
    """
    Main function to run the scraper.
    """
    if len(sys.argv) < 2:
        print("Usage: python scraper_template.py \"<Exchange Name>\"")
        print("Example: python scraper_template.py \"Coinbase\"")
        sys.exit(1)
        
    exchange_name = sys.argv[1]
    print(f"--- Starting discovery for '{exchange_name}' ---")
    
    all_leads = []

    for query_suffix in SEARCH_QUERIES:
        full_query = f"{exchange_name} {query_suffix}"
        
        html = search_google_news(full_query)
        if html:
            leads = parse_search_results(html)
            # Add the original search query to each lead for context
            for lead in leads:
                lead['search_query'] = full_query
            all_leads.extend(leads)
            print(f"  > Found {len(leads)} potential leads.")
        
        # Respectful delay between requests to avoid overwhelming the server
        time.sleep(2) 

    if not all_leads:
        print("\n--- No leads discovered. ---")
        return

    # Save the results to a CSV file
    print(f"\n--- Writing {len(all_leads)} total leads to '{OUTPUT_CSV_FILE}' ---")
    
    with open(OUTPUT_CSV_FILE, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['search_query', 'title', 'url', 'snippet']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(all_leads)
        
    print("--- Script finished successfully! ---")

if __name__ == '__main__':
    main()