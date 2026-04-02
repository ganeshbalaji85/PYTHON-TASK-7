class User:
    def __init__(self, name, id):
        self.name = name
        self.id = id

class Student(User):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)
        self.dept = dept
        self.fees = fees

class Faculty(User):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary

class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration

s = Student("Ajith", 1, "CS", 50000)
f = Faculty("Vijay", 2, 90000)
t = TempFaculty("Rajini", 3, 70000, "8 months")

print(s.name, s.dept)      
print(f.name, f.salary)     
print(t.name, t.salary, t.duration)  