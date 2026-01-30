from models.classroom import Classroom
from models.student import Student


oop = Classroom("OOP02")
oop.add_student(Student(1, "alice", 20, "S001"))
oop.add_student(Student(2, "Bob", 22, "S002"))    
print(f'{oop.name} registered {len(oop)} students')
oop.add_student(Student(3, "Charlie", 23, "S003"))
print(len(oop))
print('students in the classroom:')
for i in range(len(oop)):
    print(oop[i])