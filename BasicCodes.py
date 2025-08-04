#BASIC PYTHON PROGRAMS 15 

'''
#Program to add two numbers
num1=float(input("Enter a number: "))
num2=float(input("Enter another number:"))
Addition=num1+num2
print("The Addition of two numbers is:",Addition)
'''


'''
#Printing Maximum of two numbers
num1=float(input("Enter a number: "))
num2=float(input("Enter another number:"))
print(max(num1,num2))
'''

'''
#Finding the factorial of a Number
num=int(input("Enter the Number to find the factorial"))
fact=1
for i in range(1,num+1):
          fact*=i
print("Factorial of number:",num ,"is",fact)
'''
'''
#Finding CompoundInterest
P=float(input("Enter the Principle:"))
T=float(input("Enter the Time:"))
R=float(input("Enter the Rate of interest:"))
Amount = P* (pow((1 + R / 100),T))
CI=Amount-P
print("The Compound Interest is:",CI)
'''

'''
#Finding Area of a Circle
import math
r=float(input("Enter the Radius of the circle"))
print(math.pi)
Area=math.pi*r*r
print("Area of a cricle is ",Area)
''''

#Printing All Prime Numbers In an Interval
