'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print(self.name,self.marks)

students=[]
student1=student("Ram",90)
student2=student("Hari",95)        
students.append(student1)
students.append(student2)

for student in students:
    student.display()#o/p:Ram 90 ,Hari 95

class student:
    def __init__(self,name,marks,branch):
        self.name=name
        self.marks=marks
        self.branch=branch
    def display(self):
        print(self.name,self.marks,self.branch)

students=[]
n=int(input("Enter the the no of the students:"))
for i in range (n):
    name=input("Enter the name of the student:")
    marks=int(input("Enter the marks of the student:"))
    branch=input("Enter the branch of the student:")

    student_obj=student(name,marks,branch)
    students.append(student_obj)

for student in students:
    student.display()

print("hello")

#even number or odd number
num=int(input("Enter the number:"))
if num%2==0:
    print("Even number")
    if num==0:
        print("Zero")
    elif num>0:
        print("Positive even number")
    elif num<0:
        print("Negative even number")
    else:
        print("Invalid input")
elif num%2!=0:
    print("Odd number")
    if num>0:
        print("Positive odd number")
    elif num<0:
        print("Negative odd number")
    else:
        print("Invalid input")
else:
    print("Enter the valid number")


num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
num3=int(input("Enter the third number:"))
if num1>num2 and num1>num3:
    print("NUM1 is greater:",num1)
elif num2>num1 and num2>num3:
    print("NUM2 is greater:",num2)
elif num3>num1 and num3>num2:
    print("NUM3 is greater:",num3)
elif num1==num2==num3:
    print("All numbers are equal")
elif num1==num2 and num1>num3:
    print("both shares same value:",num1,num2)
elif num1==num3 and num1>num2:
    print("both shares same value:",num1,num3)
elif num2==num3 and num2>num1:
    print("both shares same value:",num2,num3)
else:
    print("Invalid input")
#this can be done using max function:
largest = max(num1, num2, num3)
print("Largest number:", largest)

for i in range(10, 0, -2):
    print(i)

for i in range(1, 10):
    print(i)
sum=0
i=1
for i in range(1,11):
    sum+=i
    i+=1
print("Sum of numbers from 1 to 10:", sum)

# this is a simple program to calculate the sum of numbers from 1 to 10 using a for loop. 
# The variable 'total' is initialized to 0, and then we iterate through the range of numbers 
# from 1 to 10 (inclusive). In each iteration, we add the current number 'i' to 'total'. Finally, we print the total sum.
total = 0

for i in range(1, 11):
    total += i

print(total)

# simple program to get table of a number using for loop
number = int(input("Enter a number to get its multiplication table: "))
for i in range(1,11):
    print(f"{number} X {i} = {number*i}")
for i in range(1, 6):
    print(i)

print("Finished")


for i in range(1,20):
    if i%2==0:
        print(i)
    else:
        print("INvalid")#IT will print even numbers from 1 to 20 and
                        #   for odd numbers it will print "Invalid"
for i in range(2,21,2):
    print(i)
sum=0
for i in range(2,21,2):
    sum+=i
print("Sum of even numbers from 1 to 20:", sum)
total=0
for i in range(1,21,2):
    total+=i
print("Sum of odd numbers from 1 to 20:", total)
length=len(range(1,21))
print("Length of the range from 1 to 20:", length)

for i in range(2,100,2):
    print(len(range(2,101,2)))#it will print the length of the range from 2 to 100 with step size of 2
for i in range(2,101,2):
    continue
length=len(range(2,101,2))
print("Length of the range from 2 to 100 with step size of 2:",length)
# 
count=0
for i in range(1,101):
    if i%2==0:
        count+=1
print("Count of even numbers from 1 to 100:",count)  

for i in range(1,20):
    if i%3==0:
        continue
    print(i)
for i in range(1,20):
    if i==15:
        break
    print(i)

for i in range(1, 21):
    if i == 15:
        break

    if i % 3 == 0:
        continue

    print(i)

for i in range(1, 3):
    for j in range(1, 4):
        print("*", end=" ")
    print()
for i in range(1, 4):
    for j in range(1, 4):
        print(j, end=" ")
    print()
for i in range(1, 4):
    for j in range(1, 4):
        print(i, end=" ")
    print()

for i in range(1, 5):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

for i in range(5, 0, -1):
    for j in range(i-1,0,-1):
        print("*", end=" ")
    print()

for i in range(4, 0, -1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

for i in range(5,0,-1):
    print(i)

for i in range(5, 0, -1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

for i in range(3, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()
for i in range(3, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()

for i in range(1, 5):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()
for i in range(1, 5):
    for j in range(1, i+1):
        print(i, end=" ")
    print()
for i in range(1, 5):
    for j in range(1, i+1):
        print(i * j, end=" ")
    print()

# functions
def greet():
    print("Hello! Welcome to Python")

greet() 

def welcome():
    print("Welcome")

welcome()
welcome()'''


def add(a, b):
    return a + b

result = add(10, 20)
print(result)

def multiply(a, b):
    return a * b

x = multiply(4, 5)
print(x + 10)