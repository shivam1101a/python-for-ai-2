"""lists - any data type"""

age = 25
has_lincense = True

my_list = ["Dave", 25, age, has_lincense, False]

my_list[0]
my_list[-1]

my_list.append("alice")

""" dictonary """
my_dict = {}  # empty

person = {"name": "alice", "age": 25, "city": "New York"}

person["name"] = "dave"

person["license"] = True

del person["license"]

""" 
dictonary also has functions which you can use to
"""

"""tuples-they do not change"""

point = (2, 5)
colors = ("red", "green", "blue")

colors[0] = "blue"  # error bcz immutable

"""sets - remove duplicate elements"""

empty_set = set()

fruits = set(["apple", "banana", "orange"])

# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}
