#Display all student details stored

def display_student(Students):
    if len(Students)==0:
        print("No students found...")

    else:
        for student_id,details in Students.items():
            print(f"Student_Id : {student_id}")
            print(f"Student_name : {details['name']}")
            print(f"Student_age : {details['age']}")
            print(f"Student_marks : {details['marks']}")
            print('\n')


