a=int(input("enter your first number:"))
b=int(input("enter your second number:"))
op=input("enter your operator:")
if op=="+":
    print("solution:",a+b)
elif op=="-":
    print("solution:",a-b)
elif op=="*":
    print("solution:",a*b)
elif op=="/":
    if b!=0:
        print("solution;",a/b)
    else:
        print("invalid operation")
    