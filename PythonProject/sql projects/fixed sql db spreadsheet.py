import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Select all students
sql = "SELECT * FROM students"
cursor.execute(sql)

rows = cursor.fetchall()

print("All students:")
for row in rows:
    print(row)

# Select students older than 20
sql2 = """
SELECT *
FROM students
WHERE age > 20;
"""

cursor.execute(sql2)

rows = cursor.fetchall()

print("\nStudents older than 20:")
for row in rows:
    print(row)

connection.close()