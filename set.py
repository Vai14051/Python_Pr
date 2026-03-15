my_set = {1, 2, 3, 4}
#Sets are unordered unique collections (no duplicates) 
my_set.add(5)        # {1, 2, 3, 4, 5}
my_set.remove(2)     # {1, 3, 4, 5}
my_set.discard(10)   # No error if element not found
my_set.pop()         # Removes random element

#can't access the set using indexes print(my_set[2])
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))       # {1, 2, 3, 4, 5}
print(a.intersection(b))  # {3}
print(a.difference(b))   # {1, 2}
