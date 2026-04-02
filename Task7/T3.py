from abc import ABC, abstractmethod

class AbstractUser(ABC):
    def __init__(self, name, id):
        self.name = name
        self.id = id

    @abstractmethod
    def get_details(self):
        pass


class Student(AbstractUser):
    def __init__(self, name, id, dept, fees):
        super().__init__(name, id)
        self.dept = dept
        self.fees = fees

    def get_details(self):
        return f"Student | Name: {self.name}, ID: {self.id}, Dept: {self.dept}, Fees: {self.fees}"


class Faculty(AbstractUser):
    def __init__(self, name, id, salary):
        super().__init__(name, id)
        self.salary = salary

    def get_details(self):
        return f"Faculty | Name: {self.name}, ID: {self.id}, Salary: {self.salary}"


class TempFaculty(Faculty):
    def __init__(self, name, id, salary, duration):
        super().__init__(name, id, salary)
        self.duration = duration

    def get_details(self):
        return f"TempFaculty | Name: {self.name}, ID: {self.id}, Salary: {self.salary}, Duration: {self.duration}"


students = [
    Student("Ajith", 1, "CS",      50000),
    Student("Vijay",   2, "Math",    30000),
    Student("Pradeep", 3, "Physics", 45000),
    Student("Dhanush",  4, "CS",      20000),
]

faculty = [
    Faculty("Prof. Shahrukh khan",   10, 90000),
    Faculty("Prof. Kamal",   11, 75000),
    TempFaculty("Prof. Dong lee", 12, 60000, "6 months"),
    TempFaculty("Prof. Mohanlal", 13, 55000, "3 months"),
]


students.sort(key=lambda x: x.fees)
print("Students sorted by fees (low → high):")
for s in students:
    print(" ", s.get_details())


students.sort(key=lambda x: x.fees, reverse=True)
print("\nStudents sorted by fees (high → low):")
for s in students:
    print(" ", s.get_details())


faculty.sort(key=lambda x: x.salary)
print("\nFaculty sorted by salary (low → high):")
for f in faculty:
    print(" ", f.get_details())


top_earners = sorted(faculty, key=lambda x: x.salary, reverse=True)
print("\nTop earners (using sorted()):")
for f in top_earners:
    print(" ", f.get_details())
