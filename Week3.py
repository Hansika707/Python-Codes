#j.Write a Python program that calculates the electricity bill based on the number of units consumed using if, elif, and else statements.
'''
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
'''
'''
Units=int(input("Enter the units consumed:"))
if Units>=0 and Units<=100:
    per_Unit=1.5
    Charges=Units*per_Unit
    print("The charges for the electricity consumed is",Charges)
    if Units<=100:
         Extra_Charges=Charges+25
         print("Extra charges are also added",Extra_Charges)
    else:
            print("No need Extra charges")
elif Units>=101 and Units<=200:
    per_Unit=2.5
    Charges=Units*per_Unit
    print("The charges for the electricity consumed is",Charges)
    if Units>=101 and Units<=200:
         Extra_Charges=Charges+50
         print("Extra charges are also added",Extra_Charges)
    else:
            print("No need Extra charges")
elif Units>=201 and Units<=300:
    per_Unit=4.0
    Charges=Units*per_Unit
    print("The charges for the electricity consumed is",Charges)
    if Units>=201 and Units<=300:
         Extra_Charges=Charges+75
         print("Extra charges are also added",Extra_Charges)
    else:
            print("No need Extra charges")
elif Units>=301 and Units<=500:
    per_Unit=6.0
    Charges=Units*per_Unit
    print("The charges for the electricity consumed is",Charges)
    if Units>=301 and Units<=500:
         Extra_Charges=Charges+50
         print("Extra charges are also added",Extra_Charges)
    else:
            print("No need Extra charges")
elif Units>500:
    per_Unit=7.5
    Charges=Units*per_Unit
    print("The charges for the electricity consumed is",Charges)
    if Units>500:
         Extra_Charges=Charges+150
         print("Extra charges are also added",Extra_Charges)
    else:
            print("No need Extra charges")
        
else:
    print("Please enter valid Units ")
print("N.Hansika")
print("AIE24042")
'''
#k.	Write a python program for simple ATM Withdrawal Simulation.
'''
Amount=float(input("Enter the amount:"))
Pin=int(input("Enter the pin:"))
Balance=10000
if Amount>Balance:
    print("Insufficient balance!")
else:
    Withdrawn=Amount
    print("Amount withdrawn is:",Withdrawn)
    Remaining_Balance=Balance-Withdrawn
    print("Amount remaining is:",Remaining_Balance)
print("N.Hansika")
print("AIE24042")
'''    
#l.	Write a python program to create a Menu-Driven Calculator.
'''
Num1=int(input("Enter the number:"))
Num2=int(input("Enter another number:"))
Operator=input("Enter the operator:")
if Operator=='+':
     print(Num1+Num2)
elif Operator=='-':
     print(Num1-Num2)
elif Operator=='*':
     print(Num1-Num2)
elif Operator=='/':
     print(Num1-Num2)
elif Operator=='%':
     print(Num1-Num2)
else:
    print("Enter Valid detailes")
print("N.Hansika")
print("AIE24042")
'''

#m.	Write a python program to create a Login Authentication System.
#Note: Keeps prompting until correct credentials are entered or attempts are exhausted
'''
correct_username = "admin"
correct_password = "1234"

attempts = 3

while attempts > 0:
    username = input("Enter the username: ")
    password = input("Enter the password: ")

    if username == correct_username and password == correct_password:
        print("Login Successful")
        break
    else:
        attempts -= 1
        print(f"Incorrect credentials. Attempts left: {attempts}")

if attempts == 0:
    print("You've run out of attempts.")
print("N.Hansika")
print("AIE24042")


'''
#n.	Write a python program to verify the strength of the password.
'''
password = input("Enter a password: ")
strength = 0

if len(password) >= 8:
    strength += 1
if any(c.islower() for c in password):
    strength += 1
if any(c.isupper() for c in password):
    strength += 1
if any(c.isdigit() for c in password):
    strength += 1
if any(c in "!@#$%^&*()-_+=" for c in password):
    strength += 1

if strength == 5:
    print("Very Strong Password")
elif strength >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
print("N.Hansika")
print("AIE24042")

'''
#o.	Write a python program to generate Dynamic Menu Navigation.
'''
while True:
    print("\n1.Login\n2.Check Password\n3.About\n4.Exit")
    ch = input("Choose: ")

    if ch == '1':
        u = input("Username: ")
        p = input("Password: ")
        print("Login Successful" if u == "admin" and p == "1234" else "Invalid")

    elif ch == '2':
        pwd = input("Enter Password: ")
        s = 0
        if len(pwd) >= 8: s += 1
        if any(x.islower() for x in pwd): s += 1
        if any(x.isupper() for x in pwd): s += 1
        if any(x.isdigit() for x in pwd): s += 1
        if any(x in "!@#$%" for x in pwd): s += 1
        print(["Weak", "Moderate", "Strong", "Very Strong"][min(s//2, 3)])

    elif ch == '3':
        print("Simple Menu Program by Hansika")

    elif ch == '4':
        print("Exiting..."); break

    else:
        print("Invalid Choice")

'''
# p.	Write a python program to generate the below patterns, also include the tracing tables.

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
print("N.Hansika")
print("AIE24042")
