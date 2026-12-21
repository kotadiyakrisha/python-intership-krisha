a = int (input("Enter 1st number: "))
b = int (input("Enter 2nd number: "))
c = int (input("Enetr 3rd number: "))

if a >= b and a >= c:
    print("Largest number:",a)
elif b >= a and b >= c:
    print("Largest number:",b)
else:
    print("Largest number:",c)