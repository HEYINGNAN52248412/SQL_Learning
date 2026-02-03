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

# count the number of students
sql = "SELECT COUNT(*) FROM students"
"""
return:
execute SQL: SELECT COUNT(*) FROM students
--------------------
(6,)
"""

#count the number of students who are studying Math or Physics
sql = "SELECT COUNT(*) FROM students WHERE major = 'Math' or major = 'Physics' "
"""
return:
execute SQL: SELECT COUNT(*) FROM students WHERE major = 'Math' or major = 'Physics'
--------------------
(3,)
"""

#return the sum of students' age:
sql = "SELECT SUM(age) FROM students"
"""
return:
execute SQL: SELECT SUM(age) FROM students
--------------------
(125,)
"""

#return the number of students who is studying computer science and their average GPA
sql = "SELECT COUNT(id), AVG(gpa) FROM students WHERE major = 'CS'"
"""
return:
execute SQL: SELECT SUM(id), AVG(gpa) FROM students WHERE major = 'CS'
--------------------
(3, 3.766666666666667)
"""

#only two things can be the paramter of the aggregation function:1.other aggregation function(MIN, MAX) 2. lists that are used to "GROUP BY"
sql = "SELECT name, AVG(gpa) FROM students"
"""
return:
execute SQL: SELECT name, AVG(gpa) FROM students
--------------------
('Alice', 3.466666666666667)
"""
# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)