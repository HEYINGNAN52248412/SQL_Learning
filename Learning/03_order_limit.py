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
    (6, 'Frank', 23, 'Math', 2.8),
    (7, 'Grace', 20, 'CS', 3.9) 
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?, ?, ?)", data)

# ==========================================
# practice area
# ==========================================

# sort from the youngest to oldest
sql = "SELECT * FROM students ORDER BY age"
"""
return:
execute SQL: SELECT * FROM students ORDER BY age
--------------------
(4, 'David', 19, 'Physics', 3.2)
(1, 'Alice', 20, 'CS', 3.8)
(5, 'Eve', 20, 'CS', 3.6)
(7, 'Grace', 20, 'CS', 3.9)
(3, 'Charlie', 21, 'CS', 3.9)
(2, 'Bob', 22, 'Math', 3.5)
(6, 'Frank', 23, 'Math', 2.8)
"""

#get all students that study CS, sort from the highest GPA to lowest GPA(descending), limitation:3
sql = "SELECT * FROM students WHERE major = 'CS' ORDER BY gpa DESC LIMIT 3" 
"""
return:
execute SQL: SELECT * FROM students WHERE major = 'CS' ORDER BY gpa DESC LIMIT 3
--------------------
(3, 'Charlie', 21, 'CS', 3.9)
(7, 'Grace', 20, 'CS', 3.9)
(1, 'Alice', 20, 'CS', 3.8)
"""

# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)