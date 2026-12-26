#searching student

def search_student(Students):
    key=input("Enter the student id: ")
    if key in Students:
            print(f"Student_Id : {key}")
            print(f"Student_name : {Students[key]['name']}")
            print(f"Student_age : {Students[key]['age']}")
            print(f"Student_marks : {Students[key]['marks']}")
            print('\n')

    else:
            print("student not found")
            