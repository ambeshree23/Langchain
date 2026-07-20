from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class student(BaseModel):
    name : str = "Nitish"
    age: Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt = 0, lt = 10, default=6,dcription= ' A decimL VALUE Representing the  cgpa of the student')


new_student = {'name':'Ambeshree','age': '32', 'email': 'abc3@gmail.com'}    
student = student(**new_student)
student_dict = dict(student)
print(student_dict['age'])
print(student_dict['name'])
student_json = student.model_dump_json()
print(student_json)
