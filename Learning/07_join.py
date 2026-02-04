import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# --- two tables prepared ---

# table1：student table (only dept_id, no major)
cur.execute("CREATE TABLE students (id INT, name TEXT, dept_id INT)")
students_data = [
    (1, 'Alice', 101),
    (2, 'Bob', 102),
    (3, 'Charlie', 101),
    (4, 'David', 103),
    (5, 'Eve', 999)  #999 does not exist
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?)", students_data)

# table2: dept table
cur.execute("CREATE TABLE departments (id INT, name TEXT, building TEXT)")
depts_data = [
    (101, 'CS', 'Engineering Bldg'),
    (102, 'Math', 'Science Hall'),
    (103, 'Physics', 'Lab Tower')
]
cur.executemany("INSERT INTO departments VALUES(?, ?, ?)", depts_data)

#inner join: the intersection of the two tables. if there is a major "888, biology", then it wont appear in the final result as well.
#It only display the data that matches. e.g.:"Charlie, CS"

#left join: the left table is the boss. If we cant find the corresponding data in table2, then we left there "default" or "None"
#e.g.: FROM students, LEFT JOIN departments. If so, the data of Eve will be displayed: "Eve, default"
#e.g.: From departments, LEFT JOIN students. If so, the eve cant match any data in "departments"(cuz its dept.id does not exist in table2), 
#and it will be dropped and never gonna be displayed. 

#if we dont tell the sql the rule of matching(ON), it will try to match every students with every major.(Cartesian Product)
#of course we can just write FROM students, departments. But explicitly implying that improves readability.
#cuz if you put the "departments" in FROM: 
#1.you have to write the logic of connectivity in WHERE, which will make the code quite chaos.
#2.you cant tell the difference between LEFT JOIN and INNER JOIN

# ==========================================
# practice area
# ==========================================

#our target: get the major of every students
#Eve dispeared!
sql = """
SELECT students.name, departments.name  
FROM students 
INNER JOIN departments 
ON students.dept_id = departments.id
"""

"""
return:
('Alice', 'CS')
('Bob', 'Math')
('Charlie', 'CS')
('David', 'Physics')
"""

#what if we delete "on......"
sql = """
SELECT students.name, departments.name 
FROM students 
INNER JOIN departments 
"""
"""
return:
('Alice', 'CS')
('Alice', 'Math')
('Alice', 'Physics')
('Bob', 'CS')
('Bob', 'Math')
('Bob', 'Physics')
('Charlie', 'CS')
('Charlie', 'Math')
('Charlie', 'Physics')
('David', 'CS')
('David', 'Math')
('David', 'Physics')
('Eve', 'CS')
('Eve', 'Math')
('Eve', 'Physics')
"""

# ==========================================

print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)