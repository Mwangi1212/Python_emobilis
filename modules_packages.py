import functions2 as f2
import math

# print(f2.my_function(10,2.5))


# from my_package import shapes
# print(shapes.triangle_area(3,4,5))

from my_package.shapes import triangle_area as area
print(area(3,4,5))

print(dir(math))
print(dir(f2))