# AND - both must be true
age = 25
has_license = True

can_drive = age >= 18 and has_license == True

# OR - at least one must be true
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"

drunk = True
not drunk

can_drive = age >= 18 and has_license and not drunk

"""
f stings
"""

first_name = "dave"
age = 28

greetings = f"hello {first_name}, your age is {age}"

# Changing case

text = "Hi, my name is Dave"

print(text.lower())  # "python programming"
print(text.upper())  # "PYTHON PROGRAMMING"
print(text.title())  # "Python Programming"

price = "$19.99"
print(price.strip("$"))  # "19.99"

"""
Find and replace """

message = "I love python programming language"

"python" in message
message.startswith("O")
message.endswith("language")

message.find("python")
message.count("python")

new_message = message.replace("python", "java script")
