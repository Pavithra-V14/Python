'''
A powerful, enterprise-level relational DB
Supports complex queries, JSON, indexing
Best for scalable backend systems
'''
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="pavi@123",
    port="5432"
)

conn.autocommit = True
cursor = conn.cursor()

cursor.execute("DROP DATABASE IF EXISTS course_db")
cursor.execute("CREATE DATABASE course_db")

cursor.close()
conn.close()

conn = psycopg2.connect(
    host="localhost",
    database="course_db",
    user="postgres",
    password="pavi@123",
    port="5432"
)

cursor = conn.cursor()

cursor.execute("CREATE TABLE students(id INT PRIMARY KEY,name VARCHAR(50))")
cursor.execute("CREATE TABLE courses(id INT PRIMARY KEY,name VARCHAR(50))")
cursor.execute("CREATE TABLE enrollments(student_id INT,course_id INT)")

conn.commit()

while True:
    print("\n1 Add Student")
    print("2 Add Course")
    print("3 Enroll Student")
    print("4 View Students")
    print("5 View Courses")
    print("6 View Enrollments")
    print("7 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        i = int(input("Student ID: "))
        n = input("Student Name: ")
        cursor.execute("INSERT INTO students VALUES(%s,%s)", (i,n))
        conn.commit()

    elif choice == "2":
        i = int(input("Course ID: "))
        n = input("Course Name: ")
        cursor.execute("INSERT INTO courses VALUES(%s,%s)", (i,n))
        conn.commit()

    elif choice == "3":
        s = int(input("Student ID: "))
        c = int(input("Course ID: "))
        cursor.execute("INSERT INTO enrollments VALUES(%s,%s)", (s,c))
        conn.commit()

    elif choice == "4":
        cursor.execute("SELECT * FROM students")
        for r in cursor.fetchall():
            print(r)

    elif choice == "5":
        cursor.execute("SELECT * FROM courses")
        for r in cursor.fetchall():
            print(r)

    elif choice == "6":
        cursor.execute("SELECT students.name,courses.name FROM enrollments JOIN students ON enrollments.student_id=students.id JOIN courses ON enrollments.course_id=courses.id")
        for r in cursor.fetchall():
            print(r)

    elif choice == "7":
        break

cursor.close()
conn.close()