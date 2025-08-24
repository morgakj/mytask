# glolbal scope are variables that when declare can can be accesible everywhere in the code
y=10
def myfunc():
    print(y)
myfunc()
print(y)
x= max([23,44,56,34,77])
def maxi():
    print(f"the maximum num is:{x}")
maxi()
print(f"the maximum num is:{x}")

# local scope, these are variables that can only be accessible within the function which they are define or declare
def myfunc():
    x=30
    print(x)
myfunc()
def my_min():
    m = min([23,34,22,45,40,21])
    #return m
    print(m)
my_min()
def my_max():
    y= max([23,33,44,32,50])
    print(f"the maximum number is,{y}")
my_max()
'''my_profile ={
        "name":"yusuf",
        "age":21,
        "country":"china",
        "marital_status":"single"
        }
my_profile.update({"couses":["compter sci","mathematics"]})
my_profile.update({"age":23})
my_profile.update({"country":"Nigeria"})
print(my_profile)
for keys,values in my_profile.items():
    print(my_profile)
    '''
