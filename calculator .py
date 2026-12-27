def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
while True:
    a=int(input("enter your first number:"))
    if a==0:
        break
    b=int(input("enter your second number:"))
    op=input("enter your operator:")
    if op=="+":
        print("solution:",add(a,b))
    elif op=="-":
        print("solution:",subtract(a,b))
    elif op=="*":
        print("solution:",multiply(a,b))
    elif op=="/":
        if b!=0:
            print("solution:",divide(a,b))
        else:
            print("invalid operation")
    else:
        print("wrong operation")
print("calculator closd")

    