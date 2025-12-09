from storage import save_student_data,load_student_data
from student import students


def menu():
    while True:
        user_input=input('''
            1. press1 for DATA ENTERY
            2. press2 for data view
            3. press3 for exit''')
        if user_input=="1":
            name=input("enter name: ")
            roll=int(input("enter rool: "))
            mark=int(input("enter mark: "))
            student=students(name,roll,mark)
            save_student_data(student)
        elif user_input=="2":
            load_student_data()
        elif user_input=="3":
            break
menu()