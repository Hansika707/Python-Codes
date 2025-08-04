'''
a.	Write a python code to check the eligibility to vote and print the message if he is not eligible.
b.	Write a python code to grade a student based on marks. Input marks and display grade:
Grade Rule	Grade
90–100	O
85-90	A+
80-85	A
75-80	B+
70–75	B
60–69	C
< 60	Fail

c.	Write a python code to find the largest of three numbers.
d.	Write a python code to print all even numbers up to N.
e.	Write a python code for password checker with Limited Attempts (3 attempts).
f.	Write a python code to find the Factorial of a Number.
g.	Write a python code to find the Fibonacci Series up to N terms.
h.	Write a python code to check the number is Armstrong or not
i.	Write a python program to check whether the given number is Prime Number or not.

j.	Write a Python program that calculates the electricity bill based on the number of units consumed using if, elif, and else statements.
The electricity board charges different rates based on the number of units consumed:
•	0–100 units: ₹1.5 per unit
•	101–200 units: ₹2.5 per unit
•	201–300 units: ₹4.0 per unit
•	301–500 units: ₹6.0 per unit
•	Above 500 units: ₹7.5 per unit
Add a fixed surcharge based on the slab:
•	₹25 for ≤100 units
•	₹50 for 101–200 units
•	₹75 for 201–300 units
•	₹100 for 301–500 units
•	₹150 for >500 units
k.	Write a python program for simple ATM Withdrawal Simulation.
l.	Write a python program to create a Menu-Driven Calculator.
m.	Write a python program to create a Login Authentication System.
Note: Keeps prompting until correct credentials are entered or attempts are exhausted.
n.	Write a python program to verify the strength of the password.
o.	Write a python program to generate Dynamic Menu Navigation.
p.	Write a python program to generate the below patterns, also include the tracing tables.

1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
'''


#a.	Write a python code to check the eligibility to vote and print the message if he is not eligible.
'''
Age=int(input("Enter the age :"))#Taking input from user\
if Age<=0:
        print("Please enter valid Age")
elif Age>18:
    
    print("You Are eligible to vote")#Prints if condtion is true

else:
    Yrs=18-Age
    print("You have to vote after" +str(Yrs)+   "Years")#Prints if condition is false
print("N.Hansika")
print("AIE24042")
'''

#b.	Write a python code to grade a student based on marks. Input marks and display grade:
'''
Grade Rule	Grade
90–100	          O
85-90	          A+
80-85	          A
75-80	          B+
70–75	          B
60–69	          C
< 60	         Fail
'''

'''
Marks=int(input("Enter the marks:"))
if Marks>=90 and Marks==100:
    print("You Obtained grade O")
elif Marks>=85 and Marks<90:
    print("You Obtained Grade A+")
elif Marks>=80 and Marks <85:
    print("You Obtained Grade A")
elif Marks>=75 and Marks <80:
    print("You Obtained Grade B+")
elif Marks>=70 and Marks <75:
    print("You Obtained Grade B")
elif Marks>=60 and Marks <69:
    print("You Obtained Grade C")
else:
    print("You Falied ")
print("N.Hansika")
print("AIE24042")

'''
#c.Write a python code to find the largest of three numbers.
'''
A=int(input("Enter the value of A:"))
B=int(input("Enter the value of B:"))
C=int(input("Enter the value of C:"))
if A>B and A>C:
    print("A is teh largest among three numbers:")
elif B>A and B>C:
    print("B is the largest among Three numbers:")
elif C>A and C>B:
    print("C is the largest among three numbers:")
else:
    print("Please enter All numbers")
print("N.Hansika")
print("AIE24042")  
'''
#d.Write a python code to print all even numbers up to N.
'''
Num = int(input("Enter the Number:"))
found = False
for i in range(Num):
    if i % 2 == 0:
        print(i)
        found = True
if not found:
    print("Cant print even numbers")

print("N.Hansika")
print("AIE24042")  
'''
#e.Write a python code for password checker with Limited Attempts (3 attempts).
'''
Password="AVVP"
att=3
for i in range(att):
    Input=input("Please enter password:")
    if Input==Password:
         print("Welcome")
    else:
        print("Please enter a valid password!")
print("You have attempted 3 Times")
print("N.Hansika")
print("AIE24042")
'''
#f.Write a python code to find the Factorial of a Number.
'''
Number=int(input("Enter The number:"))
fact=1
if Number<0:
    print("Factorial doest not exist for negative numbers")
if Number==0:
    print("Factorial of 0 is 1")
for i in range (1,Number+1):
    fact*=i
print(f"The factorial of number is",fact)
print("N.Hansika")
print("AIE24042")
'''
#h.Write a python code to check the number is Armstrong or not

'''
num = int(input("Enter a number: "))
digits = len(str(num))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** digits
    temp = temp // 10

if sum == num:
    print("It is an Armstrong number.")
else:
    print("It is not an Armstrong number.")
print("N.Hansika")
print("AIE24042")
'''

#g.
#i.Write a python program to check whether the given number is Prime Number or not.

Number = int(input("Enter the Number: "))
count = 0

if Number == 1:
    print("It is neither prime nor composite.")
elif Number > 1:
    for i in range(2, Number):
        if Number % i == 0:
            count += 1  # It has a divisor other than 1 and itself
    if count == 0:
        print("It is a prime number.")
    else:
        print("It is a composite number.")
else:
    print("Invalid input. Please enter a positive integer.")
print("N.Hansika")
print("AIE24042")

