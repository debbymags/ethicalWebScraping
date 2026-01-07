import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://exampleuniversity.edu"
PROGRAM_LIST_URL = "https://exampleuniversity.edu/programs"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def get_program_links():
    response = requests.get(PROGRAM_LIST_URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    program_links = []

    for link in soup.select("a.program-link"):  
        href = link.get("href")
        if href:
            program_links.append(BASE_URL + href)

    return program_links


def safe_text(soup, selector):
    element = soup.select_one(selector)
    return element.get_text(strip=True) if element else ""


def scrape_program_page(url):
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    data = {
        "name": safe_text(soup, "h1"),
        "city": safe_text(soup, ".campus-location"),
        "currency": "USD",
        "applicationFee": safe_text(soup, ".application-fee"),
        "tutionFee": safe_text(soup, ".tuition-fee"),
        "tuitionFeeType": "Per year",
        "timeFrame": safe_text(soup, ".study-mode"),
        "programDuration": safe_text(soup, ".duration"),
        "degreeAwarded": safe_text(soup, ".degree"),
        "intake1": safe_text(soup, ".intake-fall"),
        "intake2": safe_text(soup, ".intake-winter"),
        "intake3": safe_text(soup, ".intake-summer"),
        "eligibilityMEL": safe_text(soup, ".minimum-education"),
        "eligibilityLevel": safe_text(soup, ".entry-level"),
        "eligibilityGPA": safe_text(soup, ".minimum-gpa"),
        "description": safe_text(soup, ".program-description"),
        "Program Specific Requirements": safe_text(soup, ".program-requirements"),
        "Country Specific Requirements (Nigeria)": safe_text(soup, ".requirements-nigeria"),
        "Country Specific Requirements (Ghana)": safe_text(soup, ".requirements-ghana"),
        "Documents Required": safe_text(soup, ".documents-required"),
        "PGWP Availability": safe_text(soup, ".pgwp"),
        "English Language Requirements": safe_text(soup, ".english-requirements")
    }

    return data


def main():
    all_programs = []
    program_links = get_program_links()

    for url in program_links:
        print(f"Scraping: {url}")
        try:
            program_data = scrape_program_page(url)
            all_programs.append(program_data)
            time.sleep(1)  # polite delay
        except Exception as e:
            print(f"Failed to scrape {url}: {e}")

    df = pd.DataFrame(all_programs, columns=COLUMNS)
    df.to_excel("school_programs.xlsx", index=False)
    print("Saved to school_programs.xlsx")


if __name__ == "__main__":
    main()
