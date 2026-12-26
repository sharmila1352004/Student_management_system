#Updating students record

def update_student(Students):
    sd=input("Enter student id: ")
    if sd in Students:
        choice=input("which detail do u want to update? name/age/marks: ")
        up=input("enter the value:")
        if choice=='name':
            Students[sd]['name']=up
        elif choice=='age':
            Students[sd]['age']=up
        elif choice=='marks':
             Students[sd]['marks']=up
        else:
            print("invalid choice")
    print(Students[sd]['name'])
    print(Students[sd]['age'])
    print(Students[sd]['marks'])
