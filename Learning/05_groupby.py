import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.execute("CREATE TABLE students (id INT, name TEXT, age INT, major TEXT, gpa FLOAT)")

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

# calculate the average GPA of each major:
sql = "SELECT major, AVG(gpa) FROM students GROUP BY major"
"""
return:
execute SQL: SELECT major, AVG(gpa) FROM students GROUP BY major
--------------------
('CS', 3.766666666666667)
('Math', 3.15)
('Physics', 3.2)
"""

#calculate the student number of each major:
#the "major" after the GROUP BY: tell the database how we gonna display. we pack the 100 lines of data to 10 lines of display result.
#the "major" after the SELECT: attach tag to the pure data, allowing us to have a more clear look. without it, the database will only give you three numbers.
#we cant just write a list name after SELECT. It must work with GROUP BY.
sql = "SELECT major, COUNT(id) FROM students GROUP BY major"
"""
return:
execute SQL: SELECT major, COUNT(id) FROM students GROUP BY major
--------------------
('CS', 3)
('Math', 2)
('Physics', 1)
"""

#filter+group:
#1. filter all students that are under 20 2.group by major, then get their average gpa. 
sql = "SELECT major, AVG(gpa) FROM students WHERE age >= 20 GROUP BY major"
"""
return:
execute SQL: SELECT major, AVG(gpa) FROM students WHERE age >= 20 GROUP BY major
--------------------
('CS', 3.766666666666667)
('Math', 3.15)
"""

# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)