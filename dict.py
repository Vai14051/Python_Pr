student = {"name": "Alice", "age": 21, "grade": "A"}
#Dictionaries store key-value pairs and allow fast lookups.
print(student["name"])  # Output: Alice
student["age"] = 22     # Updating value
student["city"] = "New York"  # Adding new key-value pair
for i in student.keys():
    print(student[i])

print(student.keys())    # dict_keys(['name', 'age', 'grade', 'city'])
print(student.values())  # dict_values(['Alice', 22, 'A', 'New York'])
print(student.items())   # dict_items([('name', 'Alice'), ('age', 22), ...])

student.pop("age")  # Removes "age" key
student.clear()  # Empties dictionary



squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

#Data Structure	Features	Best For
#List	Ordered, Mutable	Storing sequences, dynamic data
#Tuple	Ordered, Immutable	Fixed collections, dictionary keys
#Set	Unordered, Unique	Removing duplicates, set operations
#Dictionary	Key-Value Pairs	Fast lookups, structured data