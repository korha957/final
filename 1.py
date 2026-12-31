class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.overtime_hours = []

    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
            print("Overtime added successfully.")
        else:
            print("Overtime hours must be positive.")

    def calculate_total_pay(self):
        total_overtime = sum(self.overtime_hours)
        total_pay = self.salary + (total_overtime * 50000)
        return total_pay

    def __str__(self):
        return "Name: " + self.name + \
               "\nEmployee ID: " + str(self.employee_id) + \
               "\nTotal Pay: " + str(self.calculate_total_pay())

    def __gt__(self, other):
        return self.calculate_total_pay() > other.calculate_total_pay()

employee1 = Employee("Ali", 101, 10000000)
employee2 = Employee("Sara", 102, 12000000)

employee1.add_overtime(5)
employee1.add_overtime(3)

employee2.add_overtime(4)
employee2.add_overtime(2)

print("\nFirst Employee:")
print(employee1)

print("\nSecond Employee:")
print(employee2)

print("\nComparing Employees:")

if employee1 > employee2:
    print(employee1.name, "has a higher salary.")
elif employee2 > employee1:
    print(employee2.name, "has a higher salary.")
else:
    print("Both employees have equal salaries.")
