#16th,july,2025
#Condtional statements

#1.Checking the condition using logical and
'''
a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
if(a>=10 and a==b):
    print("a and b are equal")
print("if block ended")
'''

#2.Check for password entered by user
'''
password="AVVP"
attempt=input("Enter the password")
if attempt==password:
    print("Welcome")
print("outside of if cond...")
'''

#2.1 Short-hand if for above
'''
p="AVVP"
a=input("Enter the password")
if p==a: print("Welcome")
'''

#3.Multiple values in input function using split() function
# Have to give space between input
'''
RollNumber1,RollNumber2,RollNumber3 =input("Enter the roll Numbers").split()
print('RollNumber1:'+RollNumber1,'RollNumber1:'+RollNumber2,'RollNumber1:'+RollNumber3,sep=',')
print(type(RollNumber1))
'''

#4.Check the type of character entered by user
'''
char=input("Enter your details:")
if(char.isalpha()):
    print("you entered your name")
if(char.isdigit()):
    print("You entered your roll number")
if(char.isspace()):
    print("You entered a white space")
'''
#5.Check eligibility to vote
'''
Age=int(input("Enter your age:"))
if Age>=18:
    print("Your eligible to Vote!")
else:
    yrs=18-Age
    print("You have to wait for" +str(yrs)+  "years")
'''

#6.Largest of two numbers
'''
a=int(input("Enter a number:"))
b=int(input("Enter b number:"))
if a>b:
      large=a
else:
    large=b
'''

#7.Changeing Upper case to lower /lower case to upper case


#8.Company salary bonus
'''
Salary=float(input("Enter the salary :"))
Gender=input("Enter the Gender")
if Salary>10000:
  if Gender=='Male':
     Salary1=10000+(10000*5/100)
     print("You get a bonus of 5%")
     print("Total amount is",Salary1)
  else:
    Salary2=10000+(10000*10/100)
    print("You get a bonus of 10%")
    print("Total amount is ",Salary2)

else:
    Salary<10000
    if Gender=='Male':
        Salary1=10000 +(10000*2/100)
        print("You get a bonus of 2%")
        print("Total amount is",Salary1)
    else:
        Salary2=10000+(10000/100)
        print("You get a bonus of 2%")
        print("Total amount is ",Salary2)
'''
#9.Leap year using nested if
'''
year=int(input("Enter the Year"))
if year%4==0:
         if year%100==0:
            if year%400==0:
               print(f"{year}It is a leap year")
            else:
             print(f"{year} is not a leap year")
         else:
                 print(f"{year} is a leap year")
else:
     print(f"{year} is not a leap year")
 '''
#10.Program to check the number is positive or negative or zero
'''
Number=int(input("Enter the number:"))
if Number>0:
    print("Given number is positive ")
    if Number==0:
        print("Given number is Zero")
else:
    print("Given number is negative")
'''

#11.To find the greatest among three numbers
'''
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))
if a>b:
    if a>c:
        print("The number a is greater among three ")
if b>a:
    if b>c:
        print("The number b is greater among three ")

if c>a:
    if c>b:
        print("The number c is greater among three ")
else:
    print("All are equal")

'''

#12.To find Greatest among all Four numbers
'''
a=int(input("Enter the value of a:"))
b=int(input("Enter the value of b:"))
c=int(input("Enter the value of c:"))
d=int(input("Enter the value of d:"))
if a>b:
    if a>c:
        if a>d:
        print("The number a is greater among three ")
if b>a:
    if b>c:
        if b>d:
        print("The number b is greater among three ")

if c>a:
    if c>b:
        if c>d:
        print("The number c is greater among three ")
if d>a:
    if d>b:
        if d>c:
        print("The number c is greater among three ")

        
else:
    print("All are equal")

'''

#13.To find the number is positive or negative or zero using if-elif-else
'''
Number=int(input("Enter the number:"))
if Number>0:
    print("Given number is positive ")
elif Number<0:
        print("Given number is negative")
else:
    print("Number is zero")
'''
#14.Grading System using if-elif-else
'''
Percentage=int(input("Enter the Percentage(%):"))
name=input("Enter the name:")
if Percentage>95 and Percentage<100:
    print(f"Outsanding job Grade=O+")
elif Percentage>85 and <95:
    print(f" Excellent job Grade=A+")
elif Percentage>85 and <75:
    print(f" Good job Grade=A")
elif Percentage>75 and <65:
    print(f" Well done job Grade=B+")
elif Percentage>65 and <55:
    print(f" Can improve  Grade=B")
elif Percentage>55 and <45:
    print(f" Need to improve Grade=C")
else:
    print("You falied!")
'''
    
#15.Chcek for the Department based on given Options
'''
print("Seclect your department")
print("AIML")
print("CSE")
print("CCE")
print("ECE")
Choice=input("Enter the choice:")
if(Choice==1)
   print("You Selected AIML")
elif(Choice==2)
   print("You Selected CSE")
elif(Choice==3)
   print("You Selected CCE")
elif(Choice==1)
   print("You Selected ECE")
else:
    print("Invalid")
    '''
    
#16.Check the type of charcater
'''
ch=input("Enter the Charcater:")
if(ch=isalpha()):
    print("Entered number is a character")
elif(ch=isdigit()):
    print("Entered number is a Digit")
elif(ch=isspace()):
    print("Entered number is a White space")
elif(ch=isalphanum()):
    print("Entered number is a Alpha numeric")
else:
    print("Invalid")
'''

#17.Greatest of 4 numbers
'''
a=20;b=30;c=25,d=5
if a>b and a>c and a>d:
    print("The largest number is a")
elif b>c and b>d:
    print("The largest number is b")
elif c>d 
    print("The largest number is c")
else:
    print("The largest is d")
'''
       
#18.Smallest of 4 numbers
'''
a=20;b=30;c=25,d=5
if a<b and a<c and a<d:
    print("The largest number is a")
elif b<c and b<d:
    print("The largest number is b")
elif c<d 
    print("The largest number is c")
else:
    print("The largest is d")
       
'''
#19.Calculator
'''
Op=input("Enter the operator(+,-,*,/,//,**):")
a=int(input("Enter the value of a"))
b=int(input("Enter the value of b"))
if (Op=="+"):
    result=a+b
elif(Op=='-'):
     result=a-b
elif(Op=='*'):
     result=a*b
elif(Op=='/'):
     result=a/b
elif(Op=='//'):
     result=a//b
elif(Op=='**'):
     result=a**b
else:
    print("Invalid")
print("Result",result)
'''



