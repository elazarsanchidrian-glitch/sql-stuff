import sqlite3

connection = sqlite3.connect('students.db')


cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

sql = "SELECT * FROM students"
print(sql)

cursor.execute(sql)

rows = cursor.fetchall()
print(rows)

for row in rows:
    print(row)

connection.close()


sql2 = '''SELECT *
    FROM students
    WHERE age > 20;'''