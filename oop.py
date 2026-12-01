# classes

class Person:
    # constructor
    def __init__(self, name, dob,skin_color, weight, height):
        self.name=name
        self.dob=dob
        self.skin_color=skin_color
        self.weight=weight
        self.height=height

    def display(self):
        print(f"Name is: {self.name}")
        print(f"DOB: {self.dob}")
        print(f"Skin Color: {self.skin_color}")
        print(f"Weight: {self.weight}")
        print(f"Height: {self.height}")

    def get_bmi(self):
        bmi=self.weight/(self.height**2)
        return round(bmi, 2)


p1=Person("Carol", "12/12/2000", "Black", 60, 5.6)
p2=Person("Alex", "12/12/1963", "Black", 70, 5.9)
p3=Person("Elijah", "12/12/1999", "Black", 65, 5.7)
p1.display()
p2.display()
p3.display()

print(f"{p1.name} has a BMI of {p1.get_bmi()}")
print(f"{p2.name} has a BMI of {p2.get_bmi()}")
print(f"{p3.name} has a BMI of {p3.get_bmi()}")
