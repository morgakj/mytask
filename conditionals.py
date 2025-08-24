user ='Admin'
logged_in =True
if user=='Admin' and logged_in:
    print('admin page')
else:
    print('wrong credentials') 
num =[1,2,3,4,5]
for i in num:
    if i==3:
        break
    print(i)
val = 50
def foo(val=100):
    return val
print(foo())
#funtions
def greet(name):
    print("hello" " "   + name +   ",welcome to python function")

greet("justice")
greet("morgak")
greet("aboy")
greet("chairman")
def mult(a,b):
    answer= a*b
    return answer
print(mult(2,4))
print(mult(3,5))

def add(a,b):
    adding =a+b
    return adding
print(add(15,20))
print(add(20,30))
# local scope, local scope variables are only accessible within the function which they are define
def my_min():
    m= min([2,3,4,5,6,1])
    print(m)
my_min()
