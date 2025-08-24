try:
    score = float(input("enter your score to know your grade\n"))
    if score >=70 and score <= 100:
        print("A")
    elif score >=60 and score <=69.9:
        print("B")
    elif score >=50 and score <=59.9:
        print("C")

    elif score >=45 and score <=49.9:
        print("D")

    elif score <45:
        print("F")
    else:
        print("out of range")



except ValueError:
    print("invalid entery")

