#Weight converter
unit = input("What is the unit? (kg or lbs): ").lower()
weight = int(input("What is the wight?: "))
if unit == "lbs":
    print(f"Your wight in kg is: {weight * 0.453}kg")
elif unit == "kg":
    print(f"Your weight in lbs is: {weight * 2.204}lbs")
else:
    print(f"'{unit}' was not valid")