from functools import reduce


class Faculty:
    def __init__(self, fid, name, department, salary):
        self.fid        = fid
        self.name       = name
        self.department = department
        self.salary     = salary   

    def __repr__(self):
        return f"Faculty({self.name}, {self.department}, ₹{self.salary:,.0f})"


class Student:
    def __init__(self, sid, name, course, fees):
        self.sid    = sid
        self.name   = name
        self.course = course
        self.fees   = fees         

    def __repr__(self):
        return f"Student({self.name}, {self.course}, ₹{int(self.fees):,})"



faculty_list = [
    Faculty("F01", "Dr. Ajith kumar",  "Computer Science", 95_000),
    Faculty("F02", "Prof. kamala hassan",    "Mathematics",       82_500),
    Faculty("F03", "Dr. Priyanka chopra",       "Physics",           78_000),
    Faculty("F04", "Prof. Sivakarthikeyan",   "Chemistry",         88_000),
    Faculty("F05", "Dr. Lavanya gopal",   "Electronics",       91_000),
]

students = [
    Student("S01", "Dhanush",    "B.Tech CSE",  "75000"),
    Student("S02", "Divya",   "B.Sc Physics", "45000"),
    Student("S03", "Surya",   "B.Tech ECE",  "72000"),
    Student("S04", "Simran", "B.Com",        "38000"),
    Student("S05", "Vijay",   "M.Tech CSE",  "95000"),
    Student("S06", "Sneha",  "MBA",          "1,20,000"),  
]


def parse_amount(value) -> float:
    """Accept int/float or a string like '1,20,000'."""
    if isinstance(value, (int, float)):
        return float(value)
    return float(str(value).replace(",", ""))



total_salary = reduce(
    lambda acc, f: acc + f.salary,
    faculty_list,
    0
)


total_fees = reduce(
    lambda acc, s: acc + parse_amount(s.fees),
    students,
    0
)


print("=" * 55)
print("         COLLEGE MANAGEMENT SYSTEM — REPORT")
print("=" * 55)

print("\n📋 Faculty List:")
for f in faculty_list:
    print(f"   {f.fid} | {f.name:<25} | {f.department:<17} | ₹{f.salary:>10,.0f}")

print(f"\n✅ Total Faculty Salary  : ₹{total_salary:>12,.0f}")

print("\n📋 Student List:")
for s in students:
    print(f"   {s.sid} | {s.name:<18} | {s.course:<15} | ₹{parse_amount(s.fees):>10,.0f}")

print(f"\n✅ Total Fees Collected  : ₹{total_fees:>12,.0f}")
print("=" * 55)
