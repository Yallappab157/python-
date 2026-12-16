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

'''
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