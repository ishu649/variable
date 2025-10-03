age = int(input("Enter your age: "))

if age >= 13 and age <= 19:         # First check: teenager?
    if age == 18 or age == 19:      # Nested check: 18 or 19?
        print("You are a teenager and an adult!")
    else:
        print("You are just a teenager")
else:
    print("You are not a teenager")

