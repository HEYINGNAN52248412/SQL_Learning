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

#WHERE: process the origin data by filtering the key name, before the GROUP; 
#GROUP BY: process the filtered data and group them;
#HAVING: filter the data, after the GROUP(e.g.: i dont want to see a major whose average grade is too low)
#HAVING is followed by aggregation functions, cuz they are used to select data after using those functions.

#get the average gpa of all majors, and filter those whose gpa <= 3.5
sql = "SELECT major FROM students GROUP BY major HAVING AVG(gpa)>3.5"
"""
return:
execute SQL: SELECT major FROM students GROUP BY major HAVING AVG(gpa)>3.5
--------------------
('CS',)
"""

#WHERE+HAVING application:
#1.drop all data that has a major in math
#2.calculate the average grades
#3.filter the majors whose average gpa is less than 3.5
sql = "SELECT major, AVG(gpa) FROM students WHERE major != 'Math' GROUP BY major HAVING AVG(gpa)>3.5"
"""
return:
execute SQL: SELECT major, AVG(gpa) FROM students WHERE major != 'Math' GROUP BY major HAVING AVG(gpa)>3.5
--------------------
('CS', 3.766666666666667)
"""

# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)