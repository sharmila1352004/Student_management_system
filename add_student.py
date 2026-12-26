#adding students details

def add_student(Students):
    student_id=input("Enter Student_ID: ")
    if student_id not in Students:
        student_name=str(input("Enter student name: "))
        student_age=int(input("Enter student age: "))
        student_marks=int(input("Enter marks: "))
        Students[student_id]={
            'name':student_name,
            'age': student_age,
            'marks':student_marks
        }
        print("Student added sucessfully")
    else:
        print("Duplicate ID")
