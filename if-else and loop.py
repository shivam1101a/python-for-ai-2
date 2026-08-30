temp = 31

if temp >= 30:
    print("too hot")
else:
    print("pleasant weather")

if temp >= 30:
    print("too hot")
elif temp >= 25:
    print("not that hot")
else:
    print("pleasant weather")

# ---------------------------------
score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

# -----------------------------------

has_ticket = not True
age = 18

if has_ticket:
    if age >= 18:
        print("enjoy movie")
    else:
        print("need supervision")
else:
    print("buy ticket")

""" for loop """

for i in range(5):
    print(i)

for i in range(1, 5):
    print(i)

for i in range(1, 10, 2):  # output in step of 2
    print(i)
