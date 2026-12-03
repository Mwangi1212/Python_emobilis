# inheritance makes sure you don't have to rewrite code that has already been written in a parent class. Instead, you can create a child class that inherits the attributes and methods of the parent class. This allows you to reuse code and create more specialized classes without duplicating code.

class Employee:
    def __init__(self, name, email, department, salary):
        self.name = name
        self.email = email
        self.department = department
        self.salary = salary

    def show_details(self):
        print(self.name)
        print(self.email)
        print(self.department)
        print(self.salary)

class Permanent_Employee(Employee):
    def __init__(self, name, email, department, salary, cover, increament):
        super().__init__(name, email, department, salary)
        self.cover = cover
        self.increament = increament

class Contract_Employee(Employee):
    def __init__(self, name, email, department, salary, tenure):
        super().__init__(name, email, department, salary)
        self.tenure = tenure


p1=Permanent_Employee(name="John Doe", email="john.doe@company.com", department="IT", salary=50000, cover="Britam Insurance", increament=4000)
c1=Contract_Employee(name="Jane Smith", email="jane.smith@company.com", department="HR", salary=45000, tenure=2)

p1.show_details()
c1.show_details()

# TODO
# OVERRIDING
