import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()


# table 1:students
cur.execute("CREATE TABLE students (id INT, name TEXT, gpa FLOAT)")
students_data = [
    (1, 'Alice', 3.8),
    (2, 'Bob', 3.2),
    (3, 'Charlie', 2.8),
    (4, 'David', 3.5),
    (5, 'Eve', 4.0)
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?)", students_data)

# table2:scholoarships
cur.execute("CREATE TABLE scholarships (min_gpa FLOAT)")
cur.execute("INSERT INTO scholarships VALUES(3.6)")

# ==========================================
# practice area
# ==========================================

# find every students that has a higher gpa than average
sql_1 = """
SELECT name, gpa 
FROM students 
WHERE gpa > (SELECT AVG(gpa) FROM students)
"""

print(f"execute Challenge 1: {sql_1}")
print("-" * 20)
for row in cur.execute(sql_1):
    print(row)

print("\n" + "="*30 + "\n")

# find all students that deserve the scholorship
# we check and use the number in table "scholarships". it is kind of dynamic reference.
sql_2 = """
SELECT name, gpa 
FROM students
WHERE gpa > (SELECT min_gpa FROM scholarships) 
"""

print(f"execute Challenge 2: {sql_2}")
print("-" * 20)
for row in cur.execute(sql_2):
    print(row)