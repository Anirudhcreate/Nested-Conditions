print("Select your ride:")
print("\n 1. Bike")
print("\n 2. Car")

c=(input("Enter your preference (Bike or Car): "))
if c=="Bike":
    print("Select your bike:")
    print("\n Scooter")
    print("\n Motor-bike")
    b=(input("Enter your Selection (Motor-bike or Scooter):"))
    if b=="Motor-bike":
        print("Your selection is " , b)
    else:
        print("Your selection is " , b)
elif c=="Car":
    print("Select your car:")
    print("\n Sedan")
    print("\n SUV")
    car=(input("Enter your Selection (Sedan or SUV):"))
    if car=="Sedan":
        print("Your selection is " , car)
    else:
        print("Your selection is " , car)
else:
    print("Invalid input!")
