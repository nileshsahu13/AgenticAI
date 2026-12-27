# import pydantic

from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    hobby: str
    

def insert_student_datas(student: Student):
    print(student.name)
    print(student.age)
    print(type(student.age))

student_info = {'name': 'Rishav', 'age': 'Ramesh', 'hobby': 'cricket'}
student1 = Student(**student_info)
insert_student_datas(student1)





