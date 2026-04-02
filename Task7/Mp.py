from functools import reduce


class Student:
    def __init__(self, sid, name, course, year, fees, grade, active=True):
        self.sid    = sid
        self.name   = name
        self.course = course
        self.year   = year
        self.fees   = fees
        self.grade  = grade
        self.active = active

    def get_details(self):
        status = "✅ Active" if self.active else "❌ Inactive"
        return (f"[{self.sid}] {self.name:<22} | Course : {self.course:<15} "
                f"| Year : {self.year} | Fees : ₹{self.fees:>9,.0f} "
                f"| Grade : {self.grade:<2} | {status}")

    def __repr__(self):
        return self.get_details()


class Faculty:
    def __init__(self, fid, name, dept, experience, salary, active=True):
        self.fid        = fid
        self.name       = name
        self.dept       = dept
        self.experience = experience   
        self.salary     = salary
        self.active     = active

    def get_details(self):
        status = "✅ Active" if self.active else "❌ Inactive"
        return (f"[{self.fid}] {self.name:<22} | Dept   : {self.dept:<17} "
                f"| Exp : {self.experience:>2} yrs | Salary : ₹{self.salary:>9,.0f} "
                f"| {status}")

    def __repr__(self):
        return self.get_details()



students = [
    Student("S01", "Vijay Kumar",       "B.Tech CSE",   3, 75_000, "A",  True),
    Student("S02", "Joseph ajith",      "B.Sc Physics",  1, 45_000, "B",  True),
    Student("S03", "Dhanusharasan",      "B.Tech ECE",   2, 72_000, "A+", True),
    Student("S04", "Jayam ravi",    "B.Com",         4, 38_000, "C",  False),
    Student("S05", "Vijay Anand",      "M.Tech CSE",   1, 95_000, "A",  True),
    Student("S06", "Sneha",     "MBA",           2, 1_20_000,"B+", True),
    Student("S07", "Rahul",       "B.Tech CSE",   1, 75_000, "C+", False),
    Student("S08", "Akash",     "B.Sc Chemistry",3, 42_000, "A",  True),
    Student("S09", "Jiiva",    "M.Sc Physics",  2, 58_000, "B",  True),
    Student("S10", "Ramesh","BCA",           1, 35_000, "A+", True),
]

faculty = [
    Faculty("F01", "Dr. Mgr",  "Computer Science", 12, 95_000, True),
    Faculty("F02", "Prof. Sivaji",    "Mathematics",       8, 82_500, False),
    Faculty("F03", "Dr. Rajinikanth",       "Physics",          15, 78_000, True),
    Faculty("F04", "Prof. Suresh",   "Chemistry",         6, 88_000, True),
    Faculty("F05", "Dr. Nayanthara",   "Electronics",      10, 91_000, True),
    Faculty("F06", "Prof. Arjun Reddy",    "Mathematics",       4, 74_000, True),
    Faculty("F07", "Dr. Vikram",  "Computer Science",  9, 99_000, False),
    Faculty("F08", "Prof. Saroja",   "Management",        7, 86_000, True),
]



def process(data, func):
    """HOF: applies any function to every element via map()."""
    return list(map(func, data))


def filter_data(data, predicate):
    """HOF: keeps elements matching predicate via filter()."""
    return list(filter(predicate, data))

def sort_data(data, key_func, reverse=False):
    """HOF: sorts data by any key function."""
    return sorted(data, key=key_func, reverse=reverse)

def aggregate(data, key_func, initial=0):
    """Uses reduce() to sum a numeric field across all records."""
    return reduce(lambda acc, x: acc + key_func(x), data, initial)



def section(title, char="=", width=80):
    print(f"\n{char * width}")
    print(f"  {title}")
    print(f"{char * width}")

def subsection(title):
    print(f"\n  {'─' * 74}")
    print(f"  🔹 {title}")
    print(f"  {'─' * 74}")

def print_list(items, indent="  "):
    if not items:
        print(f"{indent}  ⚠️  No records found.")
        return
    for item in items:
        print(f"{indent}{item}")

def summary_box(label, value, symbol="₹"):
    print(f"  {'─'*40}")
    print(f"  {'  ' + label:<30} {symbol}{value:>12,.0f}")
    print(f"  {'─'*40}")



section("1.  ALL RECORDS — get_details() via process() [map HOF]")

subsection("Students")

print_list(process(students, lambda s: s.get_details()))

subsection("Faculty")
print_list(process(faculty, lambda f: f.get_details()))


section("2.  SORTED DATA — sort_data() HOF with lambda keys")

subsection("Students sorted by Fees (High → Low)")
sorted_students_fees = sort_data(students, key_func=lambda s: s.fees, reverse=True)
print_list(process(sorted_students_fees, lambda s: s.get_details()))

subsection("Students sorted by Name (A → Z)")
sorted_students_name = sort_data(students, key_func=lambda s: s.name)
print_list(process(sorted_students_name, lambda s: s.get_details()))

subsection("Faculty sorted by Experience (High → Low)")
sorted_faculty_exp = sort_data(faculty, key_func=lambda f: f.experience, reverse=True)
print_list(process(sorted_faculty_exp, lambda f: f.get_details()))

subsection("Faculty sorted by Salary (High → Low)")
sorted_faculty_sal = sort_data(faculty, key_func=lambda f: f.salary, reverse=True)
print_list(process(sorted_faculty_sal, lambda f: f.get_details()))



section("3.  FILTERED DATA — filter_data() HOF with predicates")

subsection("Active Students only")
active_students = filter_data(students, lambda s: s.active)
print_list(process(active_students, lambda s: s.get_details()))

subsection("Students with Grade A or A+")
grade_a_students = filter_data(students, lambda s: s.grade in ("A", "A+"))
print_list(process(grade_a_students, lambda s: s.get_details()))

subsection("Students with Fees > ₹70,000")
high_fee_students = filter_data(students, lambda s: s.fees > 70_000)
print_list(process(high_fee_students, lambda s: s.get_details()))

subsection("Active Faculty only")
active_faculty = filter_data(faculty, lambda f: f.active)
print_list(process(active_faculty, lambda f: f.get_details()))

subsection("Faculty with Experience > 9 years")
senior_faculty = filter_data(faculty, lambda f: f.experience > 9)
print_list(process(senior_faculty, lambda f: f.get_details()))

subsection("Computer Science Department Faculty")
cs_faculty = filter_data(faculty, lambda f: f.dept == "Computer Science")
print_list(process(cs_faculty, lambda f: f.get_details()))



section("4.  TOTALS — aggregate() using reduce()")

total_fees_all       = aggregate(students,        lambda s: s.fees)
total_fees_active    = aggregate(active_students,  lambda s: s.fees)


total_salary_all     = aggregate(faculty,         lambda f: f.salary)
total_salary_active  = aggregate(active_faculty,  lambda f: f.salary)


grade_a_fees = aggregate(
    filter_data(students, lambda s: s.grade in ("A", "A+")),
    lambda s: s.fees
)


senior_salary = aggregate(
    filter_data(faculty, lambda f: f.experience > 9),
    lambda f: f.salary
)

print()
summary_box("Total Fees  (All Students)",    total_fees_all)
summary_box("Total Fees  (Active Students)", total_fees_active)
summary_box("Total Fees  (Grade A/A+ only)", grade_a_fees)
summary_box("Total Salary (All Faculty)",    total_salary_all)
summary_box("Total Salary (Active Faculty)", total_salary_active)
summary_box("Total Salary (Senior > 9 yrs)", senior_salary)


section("5.  COMBINED PIPELINE — filter → sort → map → reduce")

subsection("Top Active Students with Fees > ₹60,000, sorted by Fees")
pipeline_students = sort_data(
    filter_data(students, lambda s: s.active and s.fees > 60_000),
    key_func=lambda s: s.fees,
    reverse=True
)
print_list(process(pipeline_students, lambda s: s.get_details()))
pipeline_total = aggregate(pipeline_students, lambda s: s.fees)
summary_box("Pipeline Total Fees", pipeline_total)

subsection("Active Senior Faculty (Exp > 7 yrs), sorted by Salary")
pipeline_faculty = sort_data(
    filter_data(faculty, lambda f: f.active and f.experience > 7),
    key_func=lambda f: f.salary,
    reverse=True
)
print_list(process(pipeline_faculty, lambda f: f.get_details()))
pipeline_sal_total = aggregate(pipeline_faculty, lambda f: f.salary)
summary_box("Pipeline Total Salary", pipeline_sal_total)

section("  END OF REPORT", char="=")
