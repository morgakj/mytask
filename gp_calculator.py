# Gp calculator
print("WELCOME TO MY GP CALCULATOR")
score1 =float(input("Enter your first score\n"))
score2= float(input("Enter your second score"))
score3 =float(input("Enter your  third score\n"))
score4= float(input("Enter your forth score\n"))
score5= float(input("Enter your fifth score\n"))
score6= float(input("Enter your sixth score\n"))
cu1=int(input("enter your credit unit1\n"))
cu2=int(input("enter your credit unit2\n"))
cu3=int(input("enter your credit unit3\n"))
cu4=int(input("enter your credit unit4\n"))
cu5=int(input("enter your credit unit5\n"))
cu6=int(input("enter your credit unit6\n"))

if score1 >=70 and score1 <=100:
    result1=5
elif score1>=60 and score1<=69.9:
    result1=4
elif score1 >=50 and score1<=59.9:
    result1=3
elif score1 >=45 and score1 <=49.9:
    result1=2
elif score1 <45:
    result1=0
else:
    print(" out of range")
if score2 >=70 and score2 <=100:
    result2=5
elif score2>=60 and score2<=69.9:
    result2=4
elif score2 >=50 and score2<=59.9:
    result2=3
elif score2 >=45 and score2 <=49.9:
    result2=2
elif score2 <45:
    result2=0
else:
    print(" out of range")
if score3 >=70 and score3 <=100:
    result3=5
elif score3>=60 and score3<=69.9:
    result3=4
elif score3 >=50 and score3<=59.9:
    result3=3
elif score3 >=45 and score3 <=49.9:
    result3=2
elif score3 <45:
    result3=0
else:
    print(" out of range")
if score4 >=70 and score4 <=100:
    result4=5
elif score4>=60 and score4<=69.9:
    result4=4
elif score4 >=50 and score4<=59.9:
    result4=3
elif score4 >=45 and score4 <=49.9:
    result4=2
elif score4 <45:
    result4=0
else:
    print(" out of range")
if score5 >=70 and score5 <=100:
    result5=5
elif score5>=60 and score5<=69.9:
    result5=4
elif score5 >=50 and score5<=59.9:
    result5=3
elif score5 >=45 and score5 <=49.9:
    result5=2
elif score5 <45:
    result=0
else:
    print(" out of range")
if score6 >=70 and score6 <=100:
    result6=5
elif score6>=60 and score6<=69.9:
    result6=4
elif score6 >=50 and score6<=59.9:
    result6=3
elif score6 >=45 and score6 <=49.9:
    result6=2
elif score6 <45:
    result6=0
else:
    print(" out of range")

total = result1*cu1 + result2*cu2 + result3*cu3 +result4*cu4 +result5*cu5 + result6*cu6
totalcu= cu1 +cu2 +cu3 +cu4 +cu5 +cu6
gp =total/totalcu
print(gp)
if gp >=4.5 and gp <=5:
    print("First class")
elif gp >=3 and gp <=4.49:
    print("second class upper")
elif gp >=2 and gp <=2.9:
    print("second class lower")
elif gp >=1 and gp <=1.9:
    print("degree pass")
else:
    print("fail")
