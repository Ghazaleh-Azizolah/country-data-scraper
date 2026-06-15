import requests
from bs4 import BeautifulSoup


URL = "https://www.scrapethissite.com/pages/simple/"


def scrape_countries(limit=20):
    """
    Scrape country information from the website.
    """

    response = requests.get(URL, timeout=10)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    countries = soup.find_all(
        "div",
        class_="col-md-4 country"
    )

    data = []

    for country in countries[:limit]:

        country_name = country.find(
            "h3",
            class_="country-name"
        ).text.strip()

        info = country.find(
            "div",
            class_="country-info"
        )

        capital = info.find(
            "span",
            class_="country-capital"
        ).text.strip()

        population = int(
            info.find(
                "span",
                class_="country-population"
            ).text.strip()
        )

        area = float(
            info.find(
                "span",
                class_="country-area"
            ).text.strip()
        )

        data.append(
            (
                country_name,
                capital,
                population,
                area
            )
        )

    return data