import pickle
import os
from student import students
file_name="data.pkl"

def save_student_data(student):
    students=[]
    if os.path.exists(file_name):
        with open("data.pkl","rb") as file:
            students=pickle.load(file)
    students.append(student)
    with open("data.pkl","wb") as file:
        pickle.dump(students,file)
def load_student_data():
    with open("data.pkl","rb") as file:
        data=pickle.load(file)
    for student in data :
        print(student.display())
