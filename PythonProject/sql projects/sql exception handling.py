import sqlite3

try:
    connection = sqlite3.connect('students.db')
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    print(cursor.fetchall())
    rows = cursor.fetchall()
    for row in rows:
        print(row)

except sqlite3.Error as error:
    print(f"database error:{error}")

finally:
    if connection is not None:
        cursor.close()
