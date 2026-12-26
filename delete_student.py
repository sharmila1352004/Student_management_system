#deleting student

def delete_student(Students):
    sd=input("Enter student id: ")
    if sd in Students:
        v=Students.pop(sd)
        print(f"{v['name']}'s details deleted sucessfully")
    else:
        print("student not found")

    print(f"Updated students records: \n {Students}")
