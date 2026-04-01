# Exercise 1: Perform basic dictionary operations
a = {"name": "sid", "age": 27}
print(a)
print(a["name"])
print(len(a))

# Exercise 2: Perform dictionary operations
dict = {"a": 1, "b": 2}
dict["c"] = 3       # Add
dict["a"] = 10      # Update
del dict["b"]       # Delete
print(dict)

# Exercise 3: Dictionary from Lists
name=["sid,raj,khusbu"]
age=[27,25,28]
a={k1:k2 for k1,k2 in zip(name,age)}
print(a)


# Exercise 4: Clear Dictionary
name=["sid:27,raj:25,khusbu:28"]
name.clear()
print(name)

# Exercise 5: Merge two Python dictionaries into one
# Exercise 6: Count Character Frequencies
# Exercise 7: Access Nested Dictionary
# Exercise 8: Print the value of key ‘history’ from nested dict
# Exercise 9: Modify Nested Dictionary
# Exercise 10: Initialize dictionary with default values