
import requests
import pandas as pd
from bs4 import BeautifulSoup
import logging

# Website URL
URL = "https://en.wikipedia.org/wiki/List_of_national_libraries"

# Error logging configuration
logging.basicConfig(
    filename="scraper_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def scrape_library_tables(url=URL):
    try:
        print("Connecting to website...")

        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; LibraryDataProject/1.0)"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        print("Website connected successfully!")

        soup = BeautifulSoup(response.text, "html.parser")

        tables = soup.find_all("table", class_="wikitable")

        if not tables:
            raise ValueError("No structural tables found on the website.")

        extracted_data = []

        for table_number, table in enumerate(tables, start=1):

            rows = table.find_all("tr")

            if len(rows) < 2:
                continue

            headers = [
                cell.get_text(" ", strip=True)
                for cell in rows[0].find_all(["th", "td"])
            ]

            if not headers:
                continue

            records = []

            for row in rows[1:]:
                cells = [
                    cell.get_text(" ", strip=True)
                    for cell in row.find_all(["th", "td"])
                ]

                if cells and len(cells) == len(headers):
                    records.append(cells)

            if records:
                dataframe = pd.DataFrame(
                    records,
                    columns=headers
                )

                extracted_data.append(dataframe)

                output_file = f"library_table_{table_number}.csv"
                dataframe.to_csv(output_file, index=False)

                print(f"Table {table_number} extracted successfully.")
                print(f"Saved as: {output_file}")
                print(dataframe.head())

        if not extracted_data:
            raise ValueError("No usable table data was extracted.")

        print("\nTotal tables extracted:", len(extracted_data))

        return extracted_data

    except requests.exceptions.RequestException as error:
        logging.exception("Website connection error: %s", error)
        print("Website connection failed:", error)

    except Exception as error:
        logging.exception("Scraping error: %s", error)
        print("Something went wrong:", error)

    return []


if __name__ == "__main__":
    scrape_library_tables()
