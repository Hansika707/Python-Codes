#Homework(16th,july,2025)-Wednesday
#If annaul salary of a person is 500000/- or more he/she has to pay 20% of thier salary as income tax.
#If salary is between 400000 to 499999 the they have to 15% of thier salary to tax.
#If salary is between 300000 to 399999 then they have to pay 10% of thier salary to tax.
#If salary is less than 300000 then it is not recquired to pay income tax.
'''
Salary=float(input("Enter the Salary:"))
if(Salary>=500000):
    Tax=(20/100)*Salary
    TotalSalary=Salary-Tax
    print("After Cutting income tax percentage your Salary is ",TotalSalary)
elif(Salary>=400000 and Salary<=499999):
    Tax=(15/100)*Salary
    TotalSalary=Salary-Tax
    print("After Cutting income tax percentage your Salary is ",TotalSalary)

elif(Salary>=300000 and Salary<=399999):
    Tax=(10/100)*Salary
    TotalSalary=Salary-Tax
    print("After Cutting income tax percentage your Salary is ",TotalSalary)
else:
    print("Tax is not Recquired")
           
'''
#Task(17th,july,2025)-Thursday
#W.A.P to accept a coordinate point in xy coordinate system
#and determine in which quadrant the coordinate point lies
#W.A.P to accept the height of a person in centimeters
#and categorize the person according to their height
'''+------------+----------------------------+------------------------+
|  Height    |     Weight in kgs          |        Result          |
+------------+----------------------------+------------------------+
|  < 150     | > 60 Kg                    | Dwarf and Obese        |
|            | < 60 Kg                    | Dwarf and Healthy      |
+------------+----------------------------+------------------------+
|  = 150     | ≥ 65 Kg                    | Average and Obese      |
|            | > 60 and < 65 Kg           | Average and Healthy    |
+------------+----------------------------+------------------------+
|  > 150     | > 80 Kg                    | Tall and Obese         |
|            | > 65 and ≤ 80 Kg           | Tall and Healthy       |
+------------+----------------------------+------------------------+
'''
'''
Height=int(input("Enter the height in centimeters:"))
Weight=int(input("Enter the weight in kg's:"))
if Height<150:
    if Weight >60:
         print("You are Dwarf and Obese")
    elif Weight<60:
         print("You are Dwarf and Healthy")
elif Height==150:
    if Weight >65 :
         print("You are Average and Obese")
    elif Weight>60 and Weight<65:
         print("You are Average and Healthy")
elif Height>150:
    if Weight >80 :
         print("You are Tall and Obese")
    elif Weight>65 and Weight<80:
         print("You are Tall and Healthy")
else:
         print("Enter a number")
 '''

#4.W.A.P to accept any city from user and display monument of city
'''
+------------+------------------------+
|   City     |       Monument         |
+------------+------------------------+
|  Delhi     | Red Fort               |
|  Agra      | Taj Mahal              |
|  Hyderabad | Charminar              |
|  Mumbai    | Gateway of India       |
+------------+------------------------+
'''
'''
print("Select a City:")
print("1.Delhi")
print("2.Agra")
print("3.Hyderabad")
print("4.Mumbai")
Choice=int(input("Enter the choice:"))
if Choice==1:
    print("Monumnet of the city is Red Fort")
elif Choice==2:
    print("Monument of the city is Taj Mahal")
elif Choice==3:
    print("Monument of the city is Charminar")
elif Choice==4:
    print("Monument of the city is Gateway of India")
else:
    print("Please enter valid city ")
'''    










