def greet_me():
    print("hello")
    print("hello again")


greet_me()


def check_weather():
    temp = 25
    if temp > 30:
        print("hot")
    else:
        print("nice weather")


check_weather()

""" parameters """


def greet(name):
    print(f"hello, {name}")


greet("alice")
greet(name="dave")


def greet_me(last_name, first_name="dave"):
    print(f"hi,{first_name} {last_name}")


greet_me(last_name="ebb")


def calculator_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"total is {final_price}")


calculator_total(price=100, tax_rate=0.08, discount=10)

""" return """


def add_return(a, b):
    return a + b


result = add_return(a=5, b=10)


def double(number):
    return number * 2


result = double(5)

total = double(5) + double(3)

if double(2) > 10:
    print("big number!")


def simple_function():
    number = [1, 2, 3, 4, 5]
    first_number = number[0]
    last_number = number[-1]
    return first_number, last_number


f, l = simple_function()
