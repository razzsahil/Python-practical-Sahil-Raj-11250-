# Name: Sahil Raj
# Roll Number: 11250
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6} {self.name:<12} {self.department:<12} Rs.{self.calculate_salary():>9.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee(201, "Riya", "IT", 40000, 8000, 4000, 3000),
        PartTimeEmployee(202, "Kabir", "Support", 500, 60),
        Intern(203, "Meera", "Security", 12000, 0.9),
    ]

    print("ID     NAME         DEPARTMENT   MONTHLY SALARY")
    print("-" * 52)
    for employee in employees:
        print(employee.display_info())
    total = sum(employee.calculate_salary() for employee in employees)
    print("-" * 52)
    print(f"Total monthly expenditure: Rs.{total:.2f}")

if __name__ == "__main__":
    main()
