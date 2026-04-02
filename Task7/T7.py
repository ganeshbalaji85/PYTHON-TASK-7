from functools import reduce


class User:
    def __init__(self, uid, name, role, salary, active):
        self.uid    = uid
        self.name   = name
        self.role   = role
        self.salary = salary
        self.active = active   

    def __repr__(self):
        status = "✅" if self.active else "❌"
        return f"{status} [{self.uid}] {self.name:<20} | {self.role:<15} | ₹{self.salary:>10,.0f}"



users = [
    User("U01", "Dr. Rajinikanth",  "Faculty",   95_000, True),
    User("U02", "Dhanush",           "Student",   20_000, True),
    User("U03", "Vishal",    "Faculty",   82_500, False),
    User("U04", "Divya",          "Student",   18_000, True),
    User("U05", "Dr.Deepika padukone",       "Faculty",   78_000, True),
    User("U06", "Dulqer salman",          "Student",   22_000, False),
    User("U07", "Prof. Trisha",   "Faculty",   88_000, True),
    User("U08", "Pooja hegde",        "Student",   17_000, True),
]



def process_users(users, func):
    """
    Higher Order Function — accepts a list of users and any function.
    Applies func using map() and returns the result as a list.
    """
    return list(map(func, users))



def format_user(u):
    return str(u)


def apply_salary_hike(u):
    u.salary = round(u.salary * 1.10)
    return u


def mask_name(u):
    first = u.name.split()[0]
    return f"{first} ***"


def generate_id_card(u):
    return f"| ID: {u.uid} | Name: {u.name:<20} | Role: {u.role:<10} | Active: {'Yes' if u.active else 'No'} |"

def classify_salary(u):
    if u.salary >= 90_000:
        band = "💰 High"
    elif u.salary >= 50_000:
        band = "💵 Mid"
    else:
        band = "💸 Low"
    return f"{u.name:<22} → {band}"



def filter_users(users, predicate):
    """
    Bonus Higher Order Function — accepts a predicate function.
    Applies func using filter() and returns matching users as a list.
    """
    return list(filter(predicate, users))



def section(title):
    print(f"\n{'=' * 58}")
    print(f"  {title}")
    print(f"{'=' * 58}")



section("ALL USERS — Formatted with process_users()")
results = process_users(users, format_user)
for r in results:
    print(" ", r)

section("SALARY HIK E (+10%) — process_users() + apply_salary_hike")
hiked = process_users(users, apply_salary_hike)
for u in hiked:
    print(f"  {u.name:<22} → ₹{u.salary:>10,.0f}")

section("MASKED NAMES — process_users() + mask_name")
masked = process_users(users, mask_name)
for m in masked:
    print(" ", m)

section("ID CARDS — process_users() + generate_id_card")
cards = process_users(users, generate_id_card)
for c in cards:
    print(" ", c)

section("SALARY BANDS — process_users() + classify_salary")
bands = process_users(users, classify_salary)
for b in bands:
    print(" ", b)

section("FILTER: Active Users only — filter_users() + lambda")
active_users = filter_users(users, lambda u: u.active)
for u in active_users:
    print(" ", u)

section("FILTER: Faculty only — filter_users() + lambda")
faculty = filter_users(users, lambda u: u.role == "Faculty")
for u in faculty:
    print(" ", u)

section("COMBINED: Active Faculty Salaries (filter → process)")
active_faculty = filter_users(users, lambda u: u.active and u.role == "Faculty")
salaries       = process_users(active_faculty, lambda u: f"{u.name:<22} → ₹{u.salary:>10,.0f}")
for s in salaries:
    print(" ", s)

total = reduce(lambda acc, u: acc + u.salary, active_faculty, 0)
print(f"\n  {'Total Active Faculty Payroll':<30} → ₹{total:>10,.0f}")
print("=" * 58)