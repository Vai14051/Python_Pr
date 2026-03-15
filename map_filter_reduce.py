
from functools import reduce


numbrs=[1,2,3,4,5]

# def square(x):
#     return x*x

new = list(map(lambda x : x*x, numbrs))
print(new)

# map always return map 


def is_greater_than9(x):
    if(x>9):
        return True
    else:
        return False
    
a= [1,3,5,234,34,32,6543]

new = list(filter(lambda x: x>9,a))
print(new)



a = [1,2,3,4,5,6]

# def sum(a,b):
#     return a+b

c= reduce(lambda a,b : a+b ,a)
print(c)