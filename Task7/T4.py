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
    Faculty("Prof. Salman khan",   10, 90000),
    Faculty("Prof. Mahesh babu",   11, 75000),
    TempFaculty("Prof. Brad pitt", 12, 60000, "6 months"),
    TempFaculty("Prof. Allu arjun", 13, 55000, "3 months"),
]



names = list(map(lambda s: s.name, students))
print("Student names:")
print(" ", names)

ids = list(map(lambda s: s.id, students))
print("\nStudent IDs:")
print(" ", ids)


fees = list(map(lambda s: s.fees, students))
print("\nStudent fees:")
print(" ", fees)

discounted = list(map(lambda s: (s.name, round(s.fees * 0.9, 2)), students))
print("\nFees after 10% discount:")
for name, fee in discounted:
    print(f"  {name}: {fee}")

faculty_summary = list(map(lambda f: f"{f.name} → ₹{f.salary}", faculty))
print("\nFaculty salary summary:")
for entry in faculty_summary:
    print(" ", entry)


all_users = students + faculty
details = list(map(lambda u: u.get_details(), all_users))
print("\nAll user details via map:")
for d in details:
    print(" ", d)