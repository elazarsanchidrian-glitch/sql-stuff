import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

sql = """
SELECT *
FROM students
ORDER BY age DESC
LIMIT 3;
"""

sql = """
SELECT DISTINCT name, age
FROM students
ORDER BY age DESC
LIMIT 3;
"""

cursor.execute(sql)

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()