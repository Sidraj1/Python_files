# Exercise 1: Perform Basic Tuple Operations
tuple = (10, 20, 30,"sid",True,567)
#         0   1   2   3    4    5
#                    012
print(tuple)
print(len(tuple))
print(tuple[0])
print(tuple[3][2])  #nestedtuple

# Exercise 2: Tuple Repetition
tuple=(10, 20, 30, 40, 50)
print(tuple *3)

# Exercise 3: Slicing Tuples
tuple = (10, 20, 30, 40, 50)
print(tuple[1:4])

# Exercise 4: Reverse the tuple
tuple=(10, 20, 30, 40, 50)
print(tuple[::-1])

# Exercise 5: Access Nested Tuples
# Exercise 6: Create a tuple with single item 50
tuple = (20,)
print(tuple)

# Exercise 7: Unpack the tuple into 4 variables
tuple = (10, 20, 30, 40)
a, b, c, d = tuple
print(a,b,c,d)

# Exercise 8: Swap two tuples in Python
a=(10, 20, 30, 40, 50)
b=(1, 2, 3, 4, 5)
a,b=b,a
print(a,b)



# Exercise 9: Copy Specific Elements From Tuple
a = (10, 20, 30, 40, 50)
b= a
print(b)

copy_b = a[2:4]
print(copy_b)

# Exercise 10: List to Tuple

