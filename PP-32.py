class Person:
    def __init__(self, name, age, id, interests):
        self.name = name
        self.age = age
        self.id= id
        self.interests = interests
    def display(self):
        print(f"\n{self.name}")
        print(self.age)
        print(self.id)
        print(self.interests)


class Student(Person):
    def __init__(self, a, b, c, d, x, y, z):
        Person.__init__(self, a, b ,c, d)
        self.gpa = x
        self.major = y
        self.courses= z
    def display(self):
        Person.display(self)
        print(self.gpa)
        print(self.major)
        print(self.courses)

class Faculty(Person):
    def __init__(self, a, b, c, d, w, x, y, z):
        Person.__init__(self, a, b ,c, d)
        self.department = w
        self.designation = x
        self.salary = y
        self.given_courses = z
    def display(self):
        Person.display(self)
        print(self.department)
        print(self.designation)
        print(self.salary)
        print(self.given_courses)


s1 = Student("Edwin", 19, 1010898, "derived", 3.8, "Cyb", "Intro CS")
s1.display()

f1= Faculty("Joshua", 38, 121517, "Math", "CS", "Professor", 150000, "Intro CS")
f1.display()