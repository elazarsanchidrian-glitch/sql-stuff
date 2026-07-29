import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Select all students ordered by age
sql = """
SELECT *
FROM students
ORDER BY age;
"""

cursor.execute(sql)

rows = cursor.fetchall()

print("All students ordered by age:")
for row in rows:
    print(row)

connection.close()

#ascending


import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

sql = """
SELECT *
FROM students
ORDER BY age DESC;
"""

cursor.execute(sql)

rows = cursor.fetchall()

print("Students ordered from oldest to youngest:")
for row in rows:
    print(row)

connection.close()

import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

sql = """
SELECT *
FROM students
WHERE age > 20
ORDER BY age DESC;
"""

cursor.execute(sql)

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()