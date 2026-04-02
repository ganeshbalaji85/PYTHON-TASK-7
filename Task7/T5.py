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
    Student("Sivakarthikeyan", 1, "CS",      75000),
    Student("Vijay sethupathi",   2, "Maths",    30000),
    Student("Vimal", 3, "Physics", 45000),
    Student("Silaambarasan",  4, "CS",      60000),
    Student("Manikandan",   5, "Maths",    20000),
]

faculty = [
    Faculty("Prof. Rajini",   10, 90000),
    Faculty("Prof. Kamal",   11, 25000),
    TempFaculty("Prof. Prabhu", 12, 60000, "6 months"),
    TempFaculty("Prof. Sathyaraj", 13, 28000, "3 months"),
]



high_fee_students = list(filter(lambda s: int(s.fees) > 50000, students))
print("Students with fees > 50000:")
for s in high_fee_students:
    print(" ", s.get_details())


low_fee_students = list(filter(lambda s: int(s.fees) <= 50000, students))
print("\nStudents with fees <= 50000:")
for s in low_fee_students:
    print(" ", s.get_details())


high_salary_faculty = list(filter(lambda f: f.salary > 30000, faculty))
print("\nFaculty with salary > 30000:")
for f in high_salary_faculty:
    print(" ", f.get_details())


temp_only = list(filter(lambda f: isinstance(f, TempFaculty), faculty))
print("\nTemporary faculty only:")
for f in temp_only:
    print(" ", f.get_details())


cs_students = list(filter(lambda s: s.dept == "CS", students))
print("\nCS department students:")
for s in cs_students:
    print(" ", s.get_details())


cs_high_fee = list(filter(lambda s: s.dept == "CS" and s.fees > 50000, students))
print("\nCS students with fees > 50000:")
for s in cs_high_fee:
    print(" ", s.get_details())