#print("Hello, World ! Welcome to python", sep="/")
# to handle repetative task in python use python 

text = "apple banana orange"
fruits = text.split(" ")
print(fruits)  # Output: ['apple', 'banana', 'orange']

new_text = " - ".join(fruits)
print(new_text)  # Output: "apple - banana - orange"


name ="Alice"
age =30

print(f"{name} and this is age {age}")

# these are postional arguments
def add(a,b):
    return a+b

print(add(2,3))