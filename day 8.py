def add(a,b):
    return a+b

def subtract(a,b):
    return(a-b)

def multiply(a,b):
    return a*b

def divide(a,b):
    if b!=0:
        return a/b
    else:
        return "invalid operation"

print(add(10,5))
print(subtract(10,5))
print(multiply(10,5))
print(divide(10,5))
print(divide(10,0))




def square(n):
    return n*n

print(square(7))

def is_even(m):
 if m%2==0:
     return True
 else:
     return False

print(is_even(45))
print(is_even(34))


def bigger(g,h):
    if g>h:
        return g
    elif g<h:
        return h

print(bigger(34,780))
print(bigger(2837,732))


