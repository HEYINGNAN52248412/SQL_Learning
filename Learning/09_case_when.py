import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.execute("CREATE TABLE students (id INT, name TEXT, gpa FLOAT)")
data = [
    (1, 'Alice', 3.8),
    (2, 'Bob', 3.2),
    (3, 'Charlie', 2.8),
    (4, 'David', 3.5), 
    (5, 'Eve', 4.0)
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?)", data)


#case is a kind of function that generates contents for different cases.
# ==========================================
# practice area
# ==========================================

# generate data by "level"
# idea：GPA > 3.5 : 'Elite'
#       GPA > 3.0 : 'Good'
#       other: 'Normal'

sql = """
SELECT name, gpa,
       CASE 
            WHEN gpa > 3.5 THEN 'Elite'
            WHEN gpa > 3.0 THEN 'GOOD'
            ELSE 'Normal'
       END AS level
FROM students
"""

"""
return:
('Alice', 3.8, 'Elite')
('Bob', 3.2, 'GOOD')
('Charlie', 2.8, 'Normal')
('David', 3.5, 'GOOD')
('Eve', 4.0, 'Elite')
"""

# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)