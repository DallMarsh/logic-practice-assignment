#Dallas Marshall
#03/27/2026
age = int(input("Enter your age: ")) 
#Inputing numbers to get integer for asking about age.
if age >= 18:
    print("You are eligble")
else:
    print("Voter eligibility requires being over 18");


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
#Comparing 2 floating point numbers through a few Operators.
print(f"{num1} == {num2}: {num1 == num2}")
print(f"{num1} != {num2}: {num1 != num2}")
print(f"{num1} < {num2}: {num1 < num2}")
print(f"{num1} > {num2}: {num1 > num2}")
print(f"{num1} <= {num2}: {num1 <= num2}")
print(f"{num1} >= {num2}: {num1 >= num2}");


score = int(input("What is your test score: "))
attendance = int(input("What is your attendance rate: "))
#AND checks if both integers are true.
if score >= 70 and attendance >= 80:
    print("You Pass!")
else:
    print("You don't pass")

#Inputing Yes/No String to compare with if statement.
#OR checks if at least one is true.
student_id = input("Do you have a student id? (Yes/No): ").lower() #.Lower() reduces Uppercase strings to lowercase.
library_card = input("Do you have a library card? (Yes/No): ").lower()
if student_id == "yes" or library_card == "yes":
    print("You may enter the library")
else:
    print("You cannot enter the library without a student id or library card")


banned = input("Are you banned from the system? (Yes/No): ").lower() 
if not banned == "yes":  
    print("You have access to the system.") 
else: 
    print("Access denied due to system ban.");

gpa = float(input("Enter your GPA: "))
volunteer_hours = int(input("Enter your volunteer hours: "))
leadership = input("Do you hold a leadership role? (Yes/No): ").lower()
#You can use AND and OR Operators in the same line of code for more specific qualitys.
if gpa >= 3.5 and (volunteer_hours >= 50 or leadership == "yes"): 
    print("You qualify for the scholarship.")          
else: 
    print("You do not qualify for the scholarship.")            