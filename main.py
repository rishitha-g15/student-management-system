from optparse import Values

import mysql.connector
db = mysql.connector.connect(
    host='localhost',
    user='root',
    password='tharun1526',
    database='student_db',
    port=3307

)
cursor = db.cursor()
print("Connected Successfully!")
# adding student function
def add_student():
    student_id = int(input("enter student id:"))
    student_name = input("enter student name:")
    age = int(input("enter student age:"))
    course = input("enter student course:")

    query =  """
    INSERT INTO students
    VALUES (%s,%s,%s,%s)
    """
    values = (student_id, student_name, age, course)
    cursor.execute(query, values)
    db.commit()
    print("student added scuccesfully!")
# view students function
def view_students():
    cursor.execute("select * from students")
    students = cursor.fetchall()
    for student in students:
        print(student)
# search student function
def search_student():
    student_id = int(input("enter student id"))
    query = """select * from students where student_id = %s"""
    cursor.execute(query, (student_id,))
    student = cursor.fetchone()
    print(student)
# update student function
def update_student():

    sid = int(input("Enter Student ID: "))

    new_course = input("Enter New Course: ")

    query = """
    UPDATE students
    SET course=%s
    WHERE student_id=%s
    """

    cursor.execute(query,(new_course,sid))
    db.commit()

    print("Updated Successfully")
# delete student function
def delete_student():

    sid = int(input("Enter Student ID: "))

    query = """
    DELETE FROM students
    WHERE student_id=%s
    """

    cursor.execute(query,(sid,))
    db.commit()

    print("Deleted Successfully")
# main menu
while True:

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        break

