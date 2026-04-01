# Exercise 1: Perform Basic Set Operations
a = {1,2,3,4}
print(a)

b = {1,2,3,4,4,5}
print(b)

print("Union : ",a|b)
print("Intersection : ",a & b)
print("Difference :", a - b)
print("Difference :", b - a)



# Exercise 2: Union of Sets
a = {1,2,3}
b = {3,4,5}
print(a | b)

# Exercise 3: Intersection of Sets
a = {1, 2, 3}
b = {3, 4, 5}
print(a & b)

# Exercise 4: Difference of Sets
a = {1,2,3}
b = {3,4,5}
print(a - b)

# Exercise 5: Symmetric Difference
a = {1,2,3}
b = {3,4,5}
print(a ^ b)

# Exercise 6: Add a list of Elements to a Set
a={1,2,3,4,5}
b=[5,68,9,40]
a.update(b)
print(a)

# Exercise 7: Set Difference Update
a = {1,2,3,4}
b = {3, 4}
a.difference_update(b)
print(a)

# Exercise 8: Remove Items From Set Simultaneously
a = {1,2,3,4,5}
a.remove(2)
print(a)

# Exercise 9: Check Subset
a={1,2,3,4,5}
b={1,2}
print(b.issubset(a))


# Exercise 10: Check Superset
a={1,2}
b={1,2,3,4,5}
print(b.issuperset(a))