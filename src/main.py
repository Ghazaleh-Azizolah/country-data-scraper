from scraper import scrape_countries
from database import setup_database
from queries import (
    show_first_countries,
    show_countries_by_area,
    get_total_population
)


def main():
    print("Scraping country data...")

    countries = scrape_countries(limit=20)

    print(f"{len(countries)} countries collected successfully.")

    print("Creating database...")

    setup_database(countries)

    print("Database created successfully.")

    print("\nFirst 5 countries:")
    show_first_countries()

    print("\nCountries with area greater than 100000:")
    show_countries_by_area(100000)

    print("\nTotal population:")

    total_population = get_total_population()

    print(total_population)


if __name__ == "__main__":
    main()