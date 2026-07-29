import sqlite3
import csv

connection = sqlite3.connect("movie_theater.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM movies")
rows = cursor.fetchall()

with open("movies.csv", "w", newline="") as file:
    writer = csv.writer(file)

    # Write column names
    column_names = [description[0] for description in cursor.description]
    writer.writerow(column_names)

    # Write data
    writer.writerows(rows)

connection.close()

print("movies.csv created!")