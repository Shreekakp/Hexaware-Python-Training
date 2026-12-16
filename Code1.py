'''emp_id=1
name="Shree"
age=20
salary=50000.00
is_employed=True
print("Employee ID:", emp_id)
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Is Employed:", is_employed)

num_1=int(input("Enter first number: "))
num_2=int(input("Enter second number: "))
sum=num_1+num_2
print("Sum:", sum)

name=input("Enter your name: ")
print(name.upper())
print(name.lower())
print(len(name))

fruits=["apple", "banana", "cherry", "dates"]
print(fruits[0])
print(fruits[-1])

numbers=[1, 2, 3, 4, 5]
print(len(numbers))
print(min(numbers))
print(max(numbers))

num1 =int(input("Enter first number: "))
num2 =int(input("Enter second number: "))
print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)
print(num1//num2)

Length=int(input("Enter the length:"))
Width=int(input("Enter the width:"))
Area=Length*Width
Perimeter=2*(Length+Width)
print(Area)
print(Perimeter)

price=int(input("Enter the price:"))
quantity=int(input("Enter the quantity:"))
total_price=price*quantity
print(total_price)

fruits = ["apple", "banana", "mango", "orange"]
item = input("Enter fruit name: ")
if item in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")

a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
print(a & b)
print(a | b)
print(a ^ b)
print(a << 1)
print(a >> 1)

num=int(input("Enter a number: "))
if num>0:
    print("Positive number")
elif num<0:
    print("Negative number")
else:
    print("Zero")

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

marks = int(input("Enter marks: "))

if marks >= 90 and marks <= 100:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")

username=input("Enter username: ")
password=input("Enter password: ")
if username=="admin":
    if password=="admin123":
        print("Login successful")
    else:
        print("Incorrect password")
else:
    print("Incorrect username")

choice = int(input("Enter choice: "))
a =input("Enter first number: ")
b =input("Enter second number: ")
match choice:
    case 1:
        print("Result:", a + b)
    case 2:
        print("Result:", a - b)
    case 3:
        print("Result:", a * b)
    case 4:
        print("Result:", a / b)
    case _:
        print("Invalid choice")

for i in range(1, 101):
    print(i)

i = 100
while i >= 1:
    print(i)
    i -= 1

for i in range(2, 51, 2):
    print(i)

num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print(total)

for i in range(1, 21):
    if i == 15:
        break
    if i % 3 == 0:
        continue
    print(i)

emp_ids = [101, 102, 103, 104, 105]
search_id = int(input("Enter Employee ID: "))
for id in emp_ids:
    if id == search_id:
        print("Employee ID found")
        break
else:
    print("Employee ID not found")'''

x = 10 
def show():
    global x
    y = 20 
    print("Local variable y:", y)
    print("Global variable x:", x)
    x = 50
show()
print("Updated global variable x:", x)

















