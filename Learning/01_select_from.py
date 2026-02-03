import sqlite3

# create a temporary data base in cache
con = sqlite3.connect(":memory:")
cur = con.cursor()

# create a table of students
cur.execute("CREATE TABLE students (id INT, name TEXT, age INT, major TEXT)")
data = [
    (1, 'Alice', 20, 'CS'),
    (2, 'Bob', 22, 'Math'),
    (3, 'Charlie', 21, 'CS'),
    (4, 'David', 19, 'Physics')
]
cur.executemany("INSERT INTO students VALUES(?, ?, ?, ?)", data)

# ==========================================
# practice area
# ==========================================

#the order of printing follows the order of searching.
sql = "SELECT id, age, name, major FROM students"  

# ==========================================

# execute
print(f"execute SQL: {sql}")
print("-" * 20)
for row in cur.execute(sql):
    print(row)