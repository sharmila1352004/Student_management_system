
from add_student import add_student
from delete_student import delete_student
from display_student import display_student
from search_student import search_student
from update_student import update_student
from storage import load_students, save_students

def main():
    Students=load_students()
    while True:
        print()
        print("---STUDENT MANAGEMENT SYSTEM---")
        print()
        print("1.Adding Student")
        print("2.Deleting Student")
        print("3.Display Student")
        print("4.Search Student")
        print("5.Update Student")
        print("\n")

        choice=int(input("Enter your option: "))
        match choice:
            case 1:
                add_student(Students)
                save_students(Students)
            case 2:
                delete_student(Students)
                save_students(Students)
            case 3:
                display_student(Students)
            case 4:
                search_student(Students)
            case 5:
                update_student(Students)
                save_students(Students)
            case _:
                print("Invalid option! try again")

if __name__ =="__main__":
    main()

