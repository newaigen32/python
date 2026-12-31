age = 18
print(age == 18)
print(age != 18)
print(age > 18)
print(age >= 18)
print(age < 60)

print("-" * 20)

status = "Passed"
print(status == "Passed")
print(status == "passed")

print("-" * 20)

marks = 35
print(marks > 35)
print(marks >= 35)
print(marks != 35)
print(marks == 35)

print("-" * 20)

price = 100
print(price == 100) # this is to compare the value
print(price == 200) # this is to compare the value
print(price) # this is to print the value of price

print("-" * 20)

# using both the comparison operators and logical operators
marks = 80
passed = marks >= 35
same = marks == 100
print(passed)
print(same)

print("-" * 20)


workers = 10
print(workers == 12)
workers = 12
print(workers == 12)
print(workers)

print("-" * 20)

ticket = True
passport = False
print(ticket and passport)


print("-" * 20)

cash = False
card = True
print(cash or card)

print("-" * 20)

tests = "Passed"
bugs = 2
print(tests == "Passed" and bugs == 0)
print(tests == "Passed" or bugs == 0)

print("-" * 20)

age = 25
degree = False
print(age >= 18 and degree)
print(age >= 18 or degree)
print(not degree)

print("-" * 20)

print("Checking inside text with "in"")

menu = "idli, dosa, vada"
print("dosa" in menu)
print("pizza" in menu)

print("-" * 20)

subject = "Team Meeting on Monday"
print("Meeting" in subject)
print("monday" in subject)
print("Friday" not in subject)