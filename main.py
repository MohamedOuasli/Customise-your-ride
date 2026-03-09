#Write a program to select a ride according to your preference. The ride is divided into two major categories: 1. Bike 2. Car And further, bikes and cars are divided
#into 2 subcategories. To give the user better selection options.
ride=(input("Enter the ride C for car and B for bike: "))
if ride=="C":
    print("Which car: S for SUV and N for normal: ")
else:
    print("Which bike: S for super and N for normal: ")
