# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<5}{self.name:<10}{self.department:<8}{type(self).__name__:<18}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate, self.hours = rate, hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance / 100)

staff = [
    FullTimeEmployee(1, "Asha", "CSE", 50000, 20000, 10000, 5000),
    PartTimeEmployee(2, "Ravi", "Maths", 500, 80),
    Intern(3, "Meera", "CSE", 10000, 90),
    FullTimeEmployee(4, "Kabir", "Admin", 40000, 16000, 8000, 2000),
]

print(f"{'ID':<5}{'Name':<10}{'Dept':<8}{'Type':<18}{'Salary':>10}")
total = 0
for e in staff:  # polymorphic call
    sal = e.calculate_salary()
    total += sal
    print(e.display_info() + f"{sal:>10.2f}")
print(f"\nTotal monthly expenditure: {total:.2f}")
