import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# create DB
cur.execute("CREATE TABLE students (id INT, name TEXT, age INT, major TEXT, gpa FLOAT)")

# insert in more data
data = [
    (1, 'Alice', 20, 'CS', 3.8),
    (2, 'Bob', 22, 'Math', 3.5),
    (3, 'Charlie', 21, 'CS', 3.9),
    (4, 'David', 19, 'Physics', 3.2),
    (5, 'Eve', 20, 'CS', 3.6),
    (6, 'Frank', 23, 'Math', 2.8)
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?, ?, ?)", data)

# ==========================================
# practice area
# ==========================================

#select: what columns we gonna print
#from: from what data base
#where: restrictions

#select all students that have a major of cs
sql = "SELECT * FROM students WHERE major = 'CS'"
"""
return:
execute SQL: SELECT * FROM students WHERE major = 'CS'
--------------------
(1, 'Alice', 20, 'CS', 3.8)
(3, 'Charlie', 21, 'CS', 3.9)
(5, 'Eve', 20, 'CS', 3.6)

"""

#select all students that have a GPA above 3.6
sql = "SELECT * FROM students WHERE gpa >= 3.6"
"""
return:
execute SQL: SELECT * FROM students WHERE gpa >= 3.6
--------------------
(1, 'Alice', 20, 'CS', 3.8)
(3, 'Charlie', 21, 'CS', 3.9)
(5, 'Eve', 20, 'CS', 3.6)
"""

#select all students that have a GPA above 3.7 and hais a major of CS
sql = "SELECT * FROM students WHERE gpa >= 3.7 and major = 'CS'"
"""
return:
execute SQL: SELECT * FROM students WHERE gpa >= 3.7 and major = 'CS'
--------------------
(1, 'Alice', 20, 'CS', 3.8)
(3, 'Charlie', 21, 'CS', 3.9)
"""

#select all students that have a major of CS or Physics
sql = "SELECT * FROM students WHERE major = 'CS' or major == 'Physics'"
"""
return:
execute SQL: SELECT * FROM students WHERE major = 'CS' or major = 'Physics'
--------------------
(1, 'Alice', 20, 'CS', 3.8)
(3, 'Charlie', 21, 'CS', 3.9)
(4, 'David', 19, 'Physics', 3.2)
(5, 'Eve', 20, 'CS', 3.6)
"""
# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)