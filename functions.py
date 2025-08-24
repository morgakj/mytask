
def adition():
    num1= int(input("Enter a number\n"))
    num2= float(input("Enter a number\n"))
    num3 = num1 +num2
    print(num3)
adition()
def mult():

    num1 = float(input("Enter Num\n"))
    num2 =float(input("Enter num\n"))
    result = num1 * num2
    print(result)
mult()
def divi(first_num, second_num):
    result = first_num / second_num
    return result

# Example usage
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Result:", divi(num1, num2))

def sub(num1, num2):
    first_num= int(input("Enter the first num\n"))
    second_num= float(input("Enter a num\n"))
    total = first_num - second_num
    return total
print("total:", sub(num1, num2))


def odd_even():
    num = int(input("enter number :"))
    if num % 2==0:
        print(f"even num {num}")
    else:
        print(f" odd num {num}")
odd_even()

def area_rec(length, breadth):
    first = float(input("Enter of rec:"))
    second= float(input("Enter of a rec:"))
    area= length * breadth
    print(area)
    return area


area_rec(length, breadth) 
