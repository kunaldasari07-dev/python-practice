age=int(input("enter your age:"))
if age>=18:
    print("adult")
else: 
    print("not adult")
marks=int(input("enter your marks:"))
if marks>=90:
    print("A grade:")
elif marks>=80:
    print("B grade:")
elif marks>=60:
    print("C grade:")
elif marks>=45:
    print("D grade:")
else:
    print("Fail:")
a=int(input("enter your number:"))
if a%2==0:
    print("even number")
else:
    print("odd number:")
x=int(input("Enter first number:"))
y=int(input("Enter second number:"))
z=int(input("Enter third number:"))
if x>y and x>z:
    print("x is the largest number:",x)
elif y>x and y>z:
    print("y is the largest number:", y)
else:
    print("z is the largest number:", z)
    
