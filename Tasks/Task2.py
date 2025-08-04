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
