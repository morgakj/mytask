def my_score(a):
    if score >=70 and score<=100:
        print("A")
    elif score >=60 and score <=69.9:
        print("B")
    elif score >=50 and score <=59.9:
        print("C")
    elif score >=45 and score <=49.9:
        print("D")
    elif score < 45:
        print("F")

    else:
        print("out of range")
score = float(input("Enter your score\n"))
my_score(score) 

word = "programming"
new =""
for char in word:
    if word.count(char)==1:
        new +=char
print(new)

num =[]
num.append(2)
num.append(3)
num.append(3)
num.append(5)
print(num)
num.pop()
print(num)
num. remove(2)
print(num)
#dictionary operation
result={}
result.update({"cs101":60,"cs102":79, "mth101": 50})
print(result, type(result))
result["cs101"] +=10
print(result)
result["cs103"] =60
result["cs104"]=50
result.update({"cs105":70})
print(result)
for  keys, values  in result.items():
     print(keys,values, type(keys,))
num =1
while num in range(1,11):
    print(num)
    num+=1
x=1
while x in range(7):
    if x==3:
        continue
    print(x)
    x+=1
