count = 1
while count <=10:
    print(count)
    count = count + 1
count = 1
while count<=10:
    if count ==5:
        break
    print(count)
    count = count +1


secret = 5
while True:
    guess = int(input("enter your guess: "))
    if guess == secret:
        print("correct")
        break
    else:
        print("try again")
table = [[i*j for j in range(1,10)] for i in range(1,10)]