subjects = ["maths", "physics", "chemistry", "workshop"]
print(subjects[1])
subjects.append("graphics")
print(subjects)
for s in subjects:
    print(s)




marks = [78,85,92,66,88]
print(max(marks))
print(min(marks))
print(sum(marks))

marks =[78,35,92,28,66,45]
count=0
for m in marks:
    if m >=40:
        print(m,"pass")
        count = count +1
    else:
        print(m,"fail")
print("total pass:", count)
