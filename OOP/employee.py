
class Employee:
    def __init__(self, employee_id, name, position, salary):
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.salary = salary

    def display_info(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Position:", self.position)
        print("Salary:", self.salary)

    def increase_salary(self, amount):
        self.salary += amount


employee1 = Employee(40, "Sevinj", "Programmer", 5000)
employee2 = Employee(41, "Gamar", "Manager", 8050)
employee3 = Employee(42, "Ibrahim", "Designer", 4000)

employee1.display_info()
employee2.display_info()
employee3.display_info()

employee1.increase_salary(500)
print("Updated information:")
employee1.display_info()
