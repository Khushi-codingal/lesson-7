print("enter marks in 5 subjects")
m1 = int(input())
m2 = int(input())
m3 = int(input())
m4 = int(input())
m5 = int(input())
total = m1+m2+m3+m4+m5
average = total/5
if(average >= 91 and average <= 100):
    print("your grade is A1")
elif(average>= 81 and average < 91):
    print("your grade is A2")
elif(average>= 71 and average < 81):
    print("your grade is B1")
elif(average>= 61 and average < 71):
    print("your grade is B2")
elif(average>= 51 and average < 61):
    print("your grade is C1")
elif(average>= 41 and average < 51):
    print("your grade is C2")
elif(average>= 33 and average < 41):
    print("your grade is D1")
else:
    print("invalid input")