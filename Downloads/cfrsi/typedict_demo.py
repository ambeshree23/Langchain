from typing import TypedDict

class Person(TypedDict):
    name : str
    age : int
new_person : Person = {'name': 'Naila', 'age': 60}
print(new_person)  


class Animal(TypedDict):
    name : str
    color : str
    age : int
new_animal: Animal = {'name': 'Cat', 'color': 'black', 'age': 2}    
print(new_animal)        
