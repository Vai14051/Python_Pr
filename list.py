# mixed dataype is allowed and of same type of the List 
numbers = [1, 2, 3, 4, 5]
mixed = [10, "hello", 3.14]

#sliciing list 


print(mixed[1:])
my_list = [1, 2, 3]

my_list.append(4)   # [1, 2, 3, 4]
my_list.insert(1, 99)  # [1, 99, 2, 3, 4]
my_list.remove(2)   # [1, 99, 3, 4]
my_list.pop()       # Removes last element -> [1, 99, 3]
my_list.reverse()   # [3, 99, 1]
my_list.sort()      # [1, 3, 99]
# by doing extend and passing another list as argument it will append in the end of the list 

# efficient way to create list 
squared = [x**2 for x in range(5)]
print(squared)  # Output: [0, 1, 4, 9, 16]squared = [x**2 for x in range(5)]
print(squared)  # Output: [0, 1, 4, 9, 16]