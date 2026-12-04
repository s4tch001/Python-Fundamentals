# Class Variables = shared among all instances of a class. Defined outside the constructor. Allow you to share data among all objects created from that class.

class Student:
    class_year = 2026 # shared variable
    num_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students += 1

student1 = Student('Spongebob', 21)
student2 = Student('Patrick', 22)
student3 = Student('Squidward', 23)

print(student1.name)
print(student1.age)
print(Student.class_year)
print(student2.name)
print(student2.age)
print(Student.class_year)
print(Student.num_students)

print(f'My graduating class of {Student.class_year} has {Student.num_students} students.')
for student in [student1, student2, student3]:
    print(student.name)