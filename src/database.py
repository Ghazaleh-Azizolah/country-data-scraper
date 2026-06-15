import sqlite3


DATABASE_NAME = "countries.db"


def create_table(connection):
    """
    Create countries table if it does not exist.
    """

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS countries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        country_name TEXT NOT NULL,
        capital TEXT,
        population INTEGER,
        area REAL
    )
    """)


def insert_countries(connection, countries):
    """
    Insert country data into database.
    """

    cursor = connection.cursor()

    cursor.execute("DELETE FROM countries")

    cursor.executemany("""
    INSERT INTO countries (
        country_name,
        capital,
        population,
        area
    )
    VALUES (?, ?, ?, ?)
    """, countries)


def setup_database(countries):
    """
    Create database and save countries.
    """

    with sqlite3.connect(DATABASE_NAME) as connection:

        create_table(connection)

        insert_countries(
            connection,
            countries
        )

        connection.commit()