# Country Data Scraper

A Python application that scrapes country information from a public website, stores the extracted data in a SQLite database, and performs SQL-based data analysis.

## Features

* Scrape country data using BeautifulSoup
* Extract country name, capital, population, and area
* Store scraped data in SQLite database
* Run SQL queries for data analysis
* Clean modular architecture with separation of concerns
* Automatic database generation

## Project Structure

country-data-scraper/

├── src/
│   ├── main.py         # Application entry point
│   ├── scraper.py      # Web scraping logic
│   ├── database.py     # Database creation and data storage
│   └── queries.py      # SQL analysis queries
│
├── README.md
├── requirements.txt
└── .gitignore

## Installation

Clone the repository:

git clone <repository-url>

Go to the project directory:

cd country-data-scraper

Install dependencies:

pip install -r requirements.txt

## Usage

Run the application:

python src/main.py

## Technologies Used

* Python
* Requests
* BeautifulSoup
* SQLite
* SQL
* Web Scraping
* Modular Programming
