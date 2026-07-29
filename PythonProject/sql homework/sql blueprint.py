import sqlite3


def create_database(db_name, sql_create_table):
    """Create a database if it does not exist, if exists uses the existingdb.
     Then adds an empty table."""

    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    cursor.execute(sql_create_table)

    connection.commit()
    connection.close()

    print(f"{db_name} created successfully!")


def populate_database(db_name, sql_populate_table, table_data):
    """Adds data rows to the given table in the given database."""

    connection = sqlite3.connect(db_name)
    cursor = connection.cursor()

    for data in table_data:
        cursor.execute(
            sql_populate_table,
            data
        )

    connection.commit()
    connection.close()

    print(f"Data created successfully!")



print("*********** creating database movie theater with table movies ****************")
db_name = "movie_theater.db"

create_movies_table_sql = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    year INTEGER,
    genre TEXT
)
"""

movies = [
        ("Toy Story", 1995, "Animation"),
        ("Titanic", 1997, "Romance"),
        ("Avatar", 2009, "Sci-Fi"),
        ("Frozen", 2013, "Animation"),
        ("Jaws", 1975, "Thriller"),
        ("The Lion King", 1994, "Animation"),
        ("Inception", 2010, "Sci-Fi"),
        ("Finding Nemo", 2003, "Animation"),
        ("The Matrix", 1999, "Sci-Fi"),
        ("Up", 2009, "Animation"),
        ("The Avengers", 2012, "Action"),
        ("Jurassic Park", 1993, "Adventure"),
        ("Shrek", 2001, "Animation"),
        ("The Dark Knight", 2008, "Action"),
        ("Harry Potter and the Sorcerer's Stone", 2001, "Fantasy"),
        ("Moana", 2016, "Animation"),
        ("The Incredibles", 2004, "Animation"),
        ("Interstellar", 2014, "Sci-Fi"),
        ("The Greatest Showman", 2017, "Musical"),
        ("Coco", 2017, "Animation")
    ]

sql_populate_movies_table = """
            INSERT INTO movies (title, year, genre)
            VALUES (?, ?, ?)
            """

create_database(db_name, create_movies_table_sql)
populate_database(db_name, sql_populate_movies_table, movies)