#1. Write a program to check whether the given number is in between 1 and 100 or not.

num = int(input("Enter a number: "))
if 1 <= num <= 100:
    print("The number is in between 1 and 100.")
else:
    print("The number is not in between 1 and 100.")
    
#2.Check whether the user input number is even or odd and display it to user.

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
    
    
#3.Write a program that asks the user for a number in the range of 1 to 12. The program should display the corresponding month, where 1=january, 2=february,3=march,4=april,5=may,6=june,7=july, 8=august,9=september,10=october,11=november,12=december,The program should display an error message if the user enters a number that is outside the range of 1 to 12.

num = int(input("Enter a number (1-12): "))
if num == 1:
    print("January")
elif num == 2:
    print("February")
elif num == 3:
    print("March")
elif num == 4:
    print("April")
elif num == 5:
    print("May")
elif num == 6:
    print("June")
elif num == 7:
    print("July")  
elif num == 8:
    print("August")
elif num == 9:
    print("September")
elif num == 10:
    print("October")
elif num == 11:
    print("November")
elif num == 12:
    print("December")
else:
    print("Invalid input. Please enter a number between 1 and 12.")

#Grading system
marks = int(input("Enter your marks: "))
if marks < 25:
    print("Grade: F")
elif 25 <= marks < 45:
    print("Grade: E")
elif 45 <= marks < 50:
    print("Grade: D")
elif 50 <= marks < 60:
    print("Grade: C")
elif 60 <= marks < 80:
    print("Grade: B")
else:
    print("Grade: A")
    
#check divisible by 7

num = int(input("Enter a number: "))
if num % 7 == 0:
    print("The number is divisible by 7.")
else:
    print("The number is not divisible by 7.")
    
#Simple calculator
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operator. Please enter one of +, -, *, /.")



#car loan eligibility
salary = int(input("Enter your salary: "))
credit_score = int(input("Enter your credit score: "))

if salary >= 50000 and credit_score >= 700:
    print("Eligible")
else:
    print("Not Eligible")
    
#FizzBuzz
n = int(input("Enter a number: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 5 == 0:
    print("Buzz")
elif n % 3 == 0:
    print("Fizz")
else:
    print(n)
    
#Vowel or consonant
char = input("Enter a character: ")
if char in ['a', 'e', 'i', 'o', 'u']:
    print("Vowel")
else:
    print("Consonant")
    

#Grade (90-100 =A, example structure)
marks = int(input("Enter your marks: "))
if 90<= marks <= 100:
    print("Grade: A")
elif 80 <= marks < 89:
    print("Grade: B")
elif 70 <= marks < 79:
    print("Grade: C")
else:
    print("Grade: F")
    
    
#Write a Python program to categorize a person’s age:
age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif 13 <= age <= 19:
    print("Teenager")
else:
    print("Adult")
    

#Write a Python program to check if a given character is uppercase, lowercase, or a digit.
ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special Character")
    
    
#Write a Python program that takes a color as input ("Red", "Yellow", "Green") and outputs the corresponding action ("Stop", "Get Ready", "Go").
color = input("Enter color (Red/Yellow/Green): ").lower()

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Get Ready")
elif color == "green":
    print("Go")
else:
    print("Invalid color")
    
    
    
#Write a Python program to check eligibility for a job based on age and experience:
#Age > 18 and Experience >= 2 years: Eligible
#Otherwise: Not Eligible
age = int(input("Enter age: "))
experience = int(input("Enter years of experience: "))

if age > 18 and experience >= 2:
    print("Eligible")
else:
    print("Not Eligible")


#Write a Python program to give advice based on the temperature:
#Temperature > 30°C: "It's hot, stay hydrated!"
#Temperature between 15-30°C: "Enjoy the weather!"
#Temperature < 15°C: "It's cold, wear warm clothes!"
temp = float(input("Enter temperature: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif 15 <= temp <= 30:
    print("Enjoy the weather!" )
else:
    print("It's cold, wear warm clothes!")
    
    
#Write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price:
#Pizza: $10
#Burger: $7
#Pasta: $8
item = input("Enter item (Pizza/Burger/Pasta): ").lower()

if item == "pizza":
    print("$10")
elif item == "burger":
    print("$7")
elif item == "pasta":
    print("$8")
else:
    print("Item not available")
    
    
# Write a Python program to select players based on height:
#Height >= 6 feet: Selected
#Height < 6 feet: Not Selected

height = float(input("Enter height in feet: "))

if height >= 6:
    print("Selected")
else:
    print("Not Selected")


#Write a Python program to check if a person is eligible to watch a movie based on their age:
#Age >= 18: Allowed
#Age < 18: Not Allowed
age = int(input("Enter your age: "))

if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")
    
    
# Write a Python program to check login credentials:
#Username: "admin", Password: "password123"
#If correct, print "Access Granted"; otherwise, print "Access Denied."
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")
    

#Write a Python program that takes a month number (1–12) and outputs the corresponding season:
#12, 1, 2: "Winter"
#3, 4, 5: "Spring"
#6, 7, 8: "Summer"
#9, 10, 11: "Autumn"
month = int(input("Enter month number (1-12): "))

if month in [12, 1, 2]:
    print("Winter")
elif month in [3, 4, 5]:
    print("Spring")
elif month in [6, 7, 8]:
    print("Summer")
elif month in [9, 10, 11]:
    print("Autumn")
else:
    print("Invalid month")
    