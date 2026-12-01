class Circle:

    def __init__(self, radius):
       self.radius = radius

    def area(self):
           return 22/7* self.radius ** 2
       
    def circumference(self):
           return 2*22/7*self.radius

    def print_details(self):
           print("Radius is: ", self.radius)
           print("Area is: ", self.area())
           print("Circumference is: ", self.circumference())


c1=Circle(10)
c2=Circle(7)
c3=Circle(5)

c1.print_details()
c2.print_details()
c3.print_details()
