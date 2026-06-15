import sqlite3

DATABASE_NAME = "countries.db"


def show_first_countries(limit=5):
    """
    Display first countries from database.
    """

    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM countries LIMIT ?",
            (limit,)
        )

        rows = cursor.fetchall()

        for row in rows:
            print(row)


def show_countries_by_area(min_area=0):
    """
    Display countries with area greater than given value.
    """

    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT country_name, area
            FROM countries
            WHERE area > ?
            """,
            (min_area,)
        )

        rows = cursor.fetchall()

        for row in rows:
            print(row)


def get_total_population():
    """
    Calculate total population of all countries.
    """

    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT SUM(population) FROM countries"
        )

        total = cursor.fetchone()[0]

        return total