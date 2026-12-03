def add(a,b,c):
    res=a+b+c
    return res

    # call the function
# print(add(a=9, b=7, c=6))

def addition(*nums): 
    """
    This function takes any number of arguments and returns their sum.
    Integers or floats can be passed as arguments.
    returns:
        total (int or float): The sum of all the arguments passed to the function.
    """

    total=sum(nums)
    return total

# print(addition(8,10,6,5,4))
# print(addition(3,4,6))

def build_profile(**kwargs):
    for k,w in kwargs.items():
     print(f"{k} : {w}")


def fancy_functions(name, *nums, **kwargs):
   print(name)
   print(nums)
   print(kwargs)


# build_profile(age=100, name="Carol", experience="100")
# anonymous== # lambda
# def square(num):
#    return num*num
# result=square(5)
# print result

square=lambda num: num*num
print(square(5))

res=square(2.9)
print(res)

surface_area_cylinder=lambda r,h:22/7*r**2*2 + 22/7*2*r*h

print(surface_area_cylinder(r=7, h=4))

people=[
   {"name":"Carol", "age":23},
   {"name":"Alex", "age":60},
   {"name":"Elijah", "age":24}  
]

sorted_by_age= sorted(people, key=lambda x: x["age"], reverse=True  )
print(sorted_by_age)

# modules and packages
def my_function(a:int,b:float):
   return a/b

   

