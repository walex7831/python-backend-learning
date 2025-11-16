# your_name = "Adewole"
# your_age = 18
# your_goal = "Become a backend developer"

# print("Name:", your_name)
# print("Age:", your_age)
# print("Goal:", your_goal)


# print("Hello World 😒")
# print("*" * 10)


# x = 1


# print("Hello World?")

# students_count = 1000
# rating = 4.99
# is_published = False


# course_name = "Python Program"
# print(len(course_name))
# print(course_name[:3])


# first = "Adewole"
# last = "Wale"
# # full = first + " " + last
# full = f"{first} {last}"
# print(full)


# course_name = "    Python Program"
# print(course_name.upper())
# print(course_name.lower())
# print(course_name.title())
# print(
#     course_name.strip()
# )  # white space will be removed. we have .rstrip() and .lstrip()
# print(course_name.find("Pro"))
# print(course_name.replace("P", "J"))
# print("Pro" in course_name)
# print("swift" not in course_name)


# x = 1
# x = 1.1
# x = 1 + 2j  # a + bi


# print(10 + 3)
# print(10 - 3)
# print(10 * 3)
# print(10 / 3)
# print(10 // 3)
# print(10 % 3)
# print(10**3)


# x = 10
# x = x + 3
# x += 3
# print(x)


# import math

# print(round(2.9))
# print(abs(-2.9))
# print(math.ceil(2.2))

# # int(x)
# # float(x)
# # bool(x)
# # str(x)

# # x = input("x: ")
# # print(type(x))
# # y = int(x) + 1
# # print(f"x: {x}, y: {y}")


# fruit = "Apple"
# print(fruit[1])


# print(bool("False"))


# age = 17
# message = "Eligible" if age >= 18 else "Not eligible"
# print(message)


# age = 2
# if age >= 18:
#     print("Eligible")
# else:
#     print("not eligible")
# print("done")


# age = 2
# if age >= 18:
#     message = "Eligible"
# else:
#     message = "not eligible"
# print("message")


# high_income = False
# good_credit = True
# student = True
# if high_income or good_credit or not student:
#     print("Eligible")


# # age should be between 18 and 65
# age = 22
# # if age >= 18 and age < 65:
# if 18 <= age < 65:
#     print("Eligible")


# # Loop
# for number in range(1, 4):
#     print("Attempt", number, number * ".")


# # forelse
# successful = False
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("successful")
#         break
# else:
#     print("Attempted 3 times and failed")


# # nested loop
# for x in range(5):
#     for y in range(3):
#         print(f"{x}, {y}")


# # iterable
# for x in "Python":
#     print(x)


# # while loop
# number = 100
# while number > 0:
#     print(number)
#     number = number // 2
#     # number //= 2


# # command = ""
# # while command != "quit":
# #     command = input(">")
# #     print("ECHO")


# # Infinite loop is a loop that runs forever
# # while True:
# #     command = input(">")
# #     print("ECHO", command)
# #     if command.lower() == "quit":
# #         break

# #  exercise to print 2, 4, 6, 8 and we have 4 even numbers
# count = 0
# for number in range(1, 10):
#     if number % 2 == 0:
#         count += 1
#         print(number)
# print(f"We have {count} even numbers")


# # Functions
# def add(a, b):
#     return a + b


# print(add(5, 7))


# def greet(first_name, last_name):
#     print(f"Hi {first_name} {last_name}")
#     print("Welcome aboard")


# greet("Adewole", "Sulaimon")


# # Types of functions:
# # 1- Perform a task
# # 2- Return a value


# def greet(name):
#     print(f"Hi {name}")


# def get_greeting(name):
#     return f"Hi {name}"


# message = get_greeting("Adewole")
# file = open("content.txt", "w")
# file.write(message)


# # Keyword argument
# def increment(number, by):
#     return number + by


# print(increment(2, by=1))


# # Default argument
# def increment(number, by=1):
#     return number + by


# print(increment(2, 5))


# # *args, wait, what?
# def multiply(*numbers):
#     total = 1
#     for number in numbers:
#         # total = total * number
#         total *= number
#     return total


# print(multiply(2, 3, 4, 5))


# count = 1
# while count <= 5:
#     print("Count is:", count)
#     # count = count + 1
#     count += 1


# # Task 1
# # check if a number is positive, negative or zero
# # number = int(input("Enter a number:"))
# # if number > 0:
# #     print("The number is positive")
# # elif number < 0:
# #     print("The number is negative")
# # else:
# #     print("The number is zero")

# # TASK 2 — For Loop
# # Print numbers from 1 to 20
# # for i in range(1, 21):
# #     print(i)

# # TASK 3 — While Loop
# # Countdown from 10 to 1
# # counter = 10
# # while counter >= 1:
# #     print(counter)
# #     counter = counter - 1


# user = {"name": "Ade", "age": 20, "is_student": False}
# print(user["name"])  # to access values
# user["age"] = 21  # to add or update values
# for key, value in user.items():  # to loop through dictionary
#     print(key, "=", value)


# # TASK 1 — Function
# # Create a function and call it with 3 different inputs
# # def multiply(a, b):
# #     return a * b


# # print(multiply(2, 5))
# # print(multiply(4, 7))
# # print(multiply(10, 6))


# # TASK 2 — List
# # Create a list of 5 names and print each one
# # names = ["sola", "kunle", "ayo", "ade", "lola"]
# # for name in names:
# #     print(name)


# # TASK 3 — Dictionary
# # Create a dictionary and print each value on a new line
# # student = {"name": "Tunde", "age": 20, "course": "Python Backend", "score": 88}

# # print(student["name"])
# # print(student["age"])
# # print(student["course"])
# # print(student["score"])


# 1. File Handling (Reading & Writing Files)
# write to a file
# file = open("notes.txt", "w")
# file.write("Hello, this is a backend test file.")
# file.close()

# # read from a file
# file = open("notes.txt", "r")
# content = file.read()
# print(content)
# file.close()

# with open("notes.txt", "a") as f:
#     f.write("\nNew line added.")

# 2. Error Handling (try / except)
# Basic try/except
# try:
#     x = 10 / 0
# except:
#     print("An error occured.")

# # Catching a specific errors
# try:
#     file = open("abc.txt")
# except FileNotFoundError:
#     print("File not found!")

# try/except/else/finally
# try:
#     num = int(2)
# except ValueError:
#     print("Invalid number!")
# else:
#     print("conversation worked.")
# finally:
#     print("Done")

# Task 1 — Write & Read
# Create a file called “data.txt”, write your name into it, then read the file and print the content.
# with open("data.txt", "w") as f:
#     f.write("Adewole Sulaimon")
# with open("data.txt", "r") as f:
#     content = f.read()
#     print(content)
# with open("data.txt", "a") as f:
#     f.write("\nBackend Developer")
#     f.write("\nLearning Python")
#     f.write("\nI am improving everyday")
#     f.write("\nOpen")


# Project 1 -  Basic calculator
# def calculator():
#     try:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number"))
#         op = input("Choose operation (+, -, *, /): ")

#         if op == "+":
#             print("Result:", num1 + num2)
#         elif op == "-":
#             print("Result:", num1 - num2)
#         elif op == "*":
#             print("Result:", num1 * num2)
#         elif op == "/":
#             print("Result:", num1 / num2)
#         else:
#             print("Invalid operation!")
#     except ValueError:
#         print("Please enter valid numbers!")
#     except ZeroDivisionError:
#         print("Cannot divide by zero!")


# calculator()


# Project 2 - Contact saver (Using file handling)
# Features
# •	Store names & phone numbers in a file
# •	View all contacts
# •	Append new contacts
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    with open("contact.txt", "a") as f:
        f.write(f"{name} - {phone}\n")
    print("Contact saved")


def view_contact():
    try:
        with open("contact.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No contacts found!")


while True:
    print("\n1. Add Contact\n2. View Contacts\n3. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contact()
    elif choice == "3":
        break
    else:
        print("Invalid operation")
