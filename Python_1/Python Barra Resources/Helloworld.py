import math
import random
import copy

print("=" * 20)
# print("Hi!, this is my first python code")

# comments
# single line comments
# multi line comments

# top comment
# x = 9 #line comment for short and quick explanation

# print("Hi \" Python \"")
# print("C:\\Python\\saitarun") #escape sequence \\

# mutli comments
# print("""Your Learning Path:
# \t - Python Basics
# \t - Data Engineering
# \t - AI """)

# age = 25
# height = 5.8
# name = "sai tarun"
# are_you_a_student = True
# something_with_no_value = None

# print(age,type(age),len(str(age)))
# print(height,type(height),len(str(height)))
# print(name,type(name),len(name))
# print(something_with_no_value,type(something_with_no_value),len(str(something_with_no_value)))

# print(name.count("s"))

# data = 42*32
# print(data)
# print(f"Solution: {data}")

# Transformations
# price = "1234,56"
# phone_no = "+49 (176) 123-4567"
# def phone(phone_no):
#     solution = phone_no.replace("+","").replace(" ","").replace("(","").replace(")","").replace("-","")
#     return solution
# print(phone(phone_no))

# csv_data = "1234,Max,USA,1970-10-05,M"
# print(csv_data.split(","))

# date = "19-01-2001"
# print(date[-len(date):-6])
# print(date[date.find("-")+1 : ]) #find method finds the mentioned argument in which postion starting from 0 if it is find in 2nd position it print 1


# variable = "sai tarun thota"
# print(date.endswith("2001"))
# print(str(10) in date)
# print(date.isalpha()) #returns false if there is no alphabits
# print(date.isnumeric()) #returns false if there is no alphabits

# type casting
# number = "123.234"
# print(type(int(number)))

# print(7//2) #returns the rounded off number
# print(7/2) #returns the rounded off float number
# print(7/3) #returns the rounded off float number
# print(7%3) #returns the reminder

# print(abs(46 - 61)) #returns the number without negative digit
# print(abs(46 - 61)) #returns the number without negative digit
# print(math.ceil(number))
# print(round(number,2)) #always rounds to even numbers
# print(math.floor(number))
# print(math.trunc(math.floor(number))) #trunc remove the decimal number and round it off

# print(random.random()) #generates random decimal numbers below 00.23232
# print(random.randint(1,6)) #generates random decimal numbers from the given range

# print(number.is_integer())
# print(isinstance(number, str)) #finds the given input is int,floor,bool or str anything

# find the even or odd number
# if random.randint(1,100) % 2 ==0:
#   print("even")
# else:
#   print("odd")

# print(any(["hi","sai","bhai"])) #any one of them should be true to return true
# print(all(["hi","","bhai"])) #all should be true to return true


# print(5<6<4)
# this returns false python works from left to right in calculation and based on precedence

# is_logged_in = True
# is_guest = False
# is_banned = False
# print((is_logged_in or is_guest) and not is_banned)

# domain = "gmail.com"
# banned_list = ["spam.com", "fake.in", "gmail.com"]
# print(domain not in banned_list)

# email = None
# print(email is not None)


# 🚀Challenge

# 1 Check if a user's name is not empty and the age is greater than or equal 18
# user_name = "None"
# age = 18

# print((user_name is not None and user_name != "") and age >= 18)

# 🚀 2 Check if the password is at least 8 charector long and does not contain spaces
# Senario 1
# password1 = "sai tarun"

# print(len(password1) >= 8 and " " not in password1 )

# Senario 2
# password2 = 128438433

# print(len(str(password2)) >= 8 and password2.is_integer())


# 🚀 3 Check if the user's email is not empty, contains '@', and ends with '.com'.
# user_email = "saitarun@gmail.com"

# print(user_email is not None and user_email != "" and "@" in user_email and user_email.endswith(".com"))


# 🚀 4 Check if a username is a string, is not None, and is longer than 5 characters.

# username = "saitarun"

# print(isinstance(username, str) and username is not None and len(username) > 5) #and " " not in username)


# 🚀 5 Check if a username is either a admin or a moderator, and either they're have not banned or they've verfied their email.

# username = "tarun.com"
# admin_list = ["sai.com"]
# moderator = ["tarun.com"]
# banned_list = ["crazy.com"]
# verfied_email = ["sai.com"]

# print((username in admin_list or username in moderator) and (username not in banned_list or username not in verfied_email))

# if else and elif

# if 0==0:
#     print("sai")
# elif 1==1:
#     print("tarun")
# elif 2==2: this will not work only elif will work with if not a standalone so the code should start with the if and then it should contine with the elif

# for simple logic use = inline-if
# for the complex logic use = Classical-if
# short_condition = "yes" if 1==1 else "No"

# match-case, use this only for matching values not for complex logic like conditions
# country = "Switzerland"
# match country:
#     case "United States":
#         print("US")
#     case "India":
#         print("IN")
#     case "Switzerland":
#         print("CH")
#     case _:
#         print("Unknown Country") #default case

# 🚀 #1 Python Challenge

# Validate the Quality and Correctness of Email Values
# email = "saitarun@gmail.com"
# email_quality = True

# email.strip()

# # Must not be empty
# if email == "":
#     print("Email must not be empty")
#     email_quality = False

# # Must contain '.' and '@'
# if not ("." in email and "@" in email):
#     print("Email must contain '.' and '@'")
#     email_quality = False

# # Must contain exactly one '@' symbol
# if email.count("@") != 1:
#     print("Email must contain exactly one '@' symbol")
#     email_quality = False

# # Must not be longer than 254 characters
# if len(email) >= 254:
#     print("Email must not be longer than 254 characters")
#     email_quality = False

# # Must end with '.com', '.org', or '.net'
# if not(email.endswith((".com",".org",".net"))):
#     print("Email must end with '.com', '.org', or '.net'")
#     email_quality = False

# # Must start and end with a letter or digit
# if not(email[0].isalnum() and email[-1].isalnum()):
#     print("Email must  start and end with a letter or digit'")
#     email_quality = False

# if email_quality:
#     print("valid email")

# 🚀 #2 Python Challenge
# Validate the Quality and Correctness of Passwords
# email = "saitarun@gmail.com"
# password = " "
# password_quality = True

# password.strip()

# # Must not be empty
# if password == "" and len(password) == 0:
#     print("password must not be empty")
#     password_quality = False

# # Must be at least 8 characters
# if len(password) <= 8:
#     print("password must be at least 8 characters")
#     password_quality = False

# # Must include at least 1 uppercase
# if not any(char.isupper() for char in password):
#     print("password must include at least 1 uppercase")
#     password_quality = False

# # Must include at least 1 lowercase
# if not any(char.islower() for char in password):
#     print("password must include at least 1 uppercase")
#     password_quality = False

# # Must not be same as the email
# if password.lower() == email.lower():
#     print("password must not be same as the email")
#     password_quality = False

# # Must not contain any spaces
# if password.count(" ") != 0:
#     print("password must not contain any spaces")
#     password_quality = False

# # Must start and end with a letter or digit
# if password and not (password[0].isalnum() and password[-1].isalnum()):
#     print("password must start and end with a letter or digit")
#     password_quality = False

# if password_quality:
#     print("Valid Password")

# 🚀Loops Python Challenge
# number = 1
# for i in range(1,11):
#     answer = number * i
#     print(f"{number} * {i} = {answer}")

# 🚀Challenge 2
# for i in range(1, 7):
#     answer = number * i
#     print("*" * answer)

# Break and Continue in the loops
# so here the loops will iterate even the conditions matches so to avoid this we use the break or continue function
# number = 1
# for i in range(1,11):
#     print(f"iteration {i}")
#     if i == 5:
#         print("It's five.")


# Break, Continue, Pass
# Breaks stops the process and exit the loops
# for i in range(1,11):
#     print(f"iteration {i}")
#     if i == 5:
#         print("It's five.")
#         break

# print("process done")

# Continue skips next iteration
# names = ["sai", "tarun" , "", "rocks"]

# for name in names:
#     if name == "":
#         continue
#         print("Empty value detected")
#     print(f"name = {name}")

# print("process done")
# skip weekends in calendar loop
# days = ["mon", "tue" , "fri", "sat"]
# weekends = ["sat", "sun"]

# this skip the iteration entirely if it founds weekend day it skip entire loop and go to first
# for day in days:
#     if day in weekends:
#         continue
#     print(f"{day}day")

# Else + Break for can be used with break + else(expected outcome) not continue + else (unexpected outcome)
# The else runs only if the loop finishes normally (without a break).
# for day in days:
#     if day in weekends:
#         break
#     print(f"{day}day")
# else:
#     print("finished without any problem")

# 🚀Python Challenge
#  Check whether if the file name appears more then once.
# file_list = ["report.csv",
#              "data.xlsx",
#              "summary.docx",
#              "report.csv",
#              "data.csv",
#             ]

# for file_name in file_list:
#     if file_list.count(file_name) > 1:
#         print(f"Duplicate file name found: {file_name}")
#         break;

# password crack 3 digit owncode
# password = 4756

# for i in range(0,10):
#     for j in range(0,10):
#         for k in range(0,10):
#             for l in range (0,10):
#                 crack = (f"{i}{j}{k}{l}")
#                 pass_int = int(crack)
#                 if pass_int == password:
#                     print(f"password cracked pin : {pass_int}")
#                     break

# 🚀Python Challenge

# attempt = 3

# while True:
#     if not attempt == 0:
#         answer = input("Do you agree (yes/no): ")
#         attempt -= 1
#         if answer == "yes":
#             print("Glad we are on the same page")
#             break
#     else:
#         print("3 Strikes, You are Out!")
#         break

# ⭐ Data structure
# List [] , Tuple (),Set {unique}, Dictionary {key: Value}

# matrix = [
#     [1,2,3],
#     ["a","b","c"],
#     ["sai","hi","hello"]
# ]


# ⭐ List methods []
lists = [2, 1, 3, 4]

# print (type(lists[1]))

# list method also create the list
# listassign = list("sai")
# print(listassign)

# the astericks will consider all and _ will skip the things
# number1, *_ , number4 = lists
# print(number1, number4)

# list .append class is used to add the item at the last of the list also called lazy adding
# lists.append(5)
# clears the list content
# lists.clear()
# remove the first occurence item (by value)
# lists.remove(3)
# remove the item by position (by position) also return what removed (default is the last item)
# lists.pop(0)
# for update we don't have any default method just use = assign operator
# lists[1] = 7

# ⭐ sorting lists

# ascending
# lists.sort()

# reverse descending
# lists.sort(reverse=True)

# sorted() this will not change original list but create the new list with sorted items
# sortedlist = sorted(lists)

# reverse() flips the list
# lists.reverse()
# print(lists)

# reversed() returns new reveresed list (keeps original)
# values = list(reversed(lists))
# print(values)


# ⭐ Copy the list

# copying using assignment operator "=" only copies (by reference) means orignal effects
# list2 = lists

# copy() creates a separate memory (by value) but it shallow copy means it only copies first level if we take an example of matrix toplevel is independent and deeper level is shared
# list2 = lists.copy()

# deepcopy() creates a separate memory (by value) it goes into deep copy we need to import module called copy

# there are two copy one is inbuilt copy and copy.copy() no difference
# listsmatrix = copy.deepcopy(lists)

# for checking the is the list is copied or shared()

# original = [["1","2"], [1,2]]
# copy1 = original
# print("Same Object?", original is copy1, "\n")

# Shallow Copy
# copy2 = original.copy()
# print("Same Object?", original is copy2)
# print("Shared Lists?", original[0] is copy2[0], "\n")

# Deep Copy
# copy3 = copy.deepcopy(original)
# print("Same Object?", original is copy3)
# print("Shared Lists?", original[0] is copy3[0], "\n")


# 💠 avoid assignment = risky & confusing
# 💠 use .copy() for the simple, flat lists
# 💠 use .deepcopy() for the nested, indepent lists

# ⭐ Combining the list
# letters = ["a", "b"]
# numbers = [1,2]
# numbers_str = ["1","2"]

# it will create another list called comb by joining them
# comb = letters + numbers
# it will create another list with separate as in one list
# comb = [letters , numbers]
# print(comb)

# changes or strch the list of one list define in front
# extended = letters.extend(numbers)

# zip() will return the list of tuples by joining one item with another item from other list ex: [(a,1)] all extra letter would be ignored both list should have equal items for pairing output would be iterator or object we need to convert it to list()

# print(list(zip(letters,numbers)))
# output [('a', 1), ('b', 2)]

# iterators & Iterables
# iterators(process, machine) will be iterating throught a iterable objects
# iterable is the data container like string, which can be iterable

# cleaned_list = []

# for l in letters:
#     # transform
#     transformed = l.upper()
#     cleaned_list.append(transformed)
#     print(cleaned_list)

# enumerate (iterable) it will give both index and value
# print(list(enumerate(letters, start=1)))
# output [(0, 'a'), (1, 'b')]
# to find the exact position of the bad data in your list
# for index, value in enumerate(letters):
#     print(index, value)

# all these returns iterator objects zip(),reverse(),enumerate(),map()
# map() returns the iterator objects once entier process is done
# print(list(map(str.upper, letters)))
# print(list(map(int, numbers_str)))
# print(list(map(str.strip, letters)))

# for n in map(str.strip, letters):
#     print(n)


# filter(function, iterable) returns the iterator objects once entier process is done in cleaned way
# aletters = ["a", "", "b", "ssas ", None, False, 1 ,2]
# aletterss = ["a", "", "b", "ssas ", "1" , "2"]
# numbers = [1,2]
# numbers_str = ["1","2"]

# None and bool removes empty data, falsy, None if we use in the filter method
# print(list(filter(None, aletters)))
# print(list(filter(bool, aletters)))

# keep only letters (alphabetic terms)
# print(list(filter(str.isalpha, aletterss)))
# 'isalpha' for 'str' objects doesn't apply to a 'NoneType','intergers' object


# lambda (x : expression) which is widely used for quick and custom logic in the functions also known as anonymous function
# normal function
# def tax (price):
#     return  price * 1.2

# lambda function can be used in any functions
# tax = lambda price : price * 1.2

# using this tax(2000)

# map(lambda price : price * 1.2)
# filter(lambda price : price * 1.2)
# sorted(lambda price : price * 1.2)

# prices = ['$12.50', '$9.99', '$100.00']
# print(list(map(lambda p: float(p.replace('$', '')), prices)))
# 1 Data Transformation
# p: float(p.replace('$', '')
# 2 Put it in Lambda
# lambda p: float(p.replace('$', '')), prices)
# 3 Map the function to iterator to manipulate my data
# map(lambda p: float(p.replace('$', '')), prices)
# output [12.5, 9.99, 100.0]

# lambda in filters where we need custom filtering

# lambda in the matrix
students = [["maria", 85], ["kumar", 90], ["max", 60]]

# row usually means one record or one horizontal line of data.
# print(list(filter(lambda row: row[1] > 80,  students)))

# 🚀 python challenge

# Keep only students with names starting with "m"
# print(students[0][0].lower().startswith("m"))


# 💠Comprehension 1.data transformation 2.loop 3.filter
# list comprehension [new_value for variable in iterable if condition]
# numbers = [1,2,3,4,5,6,7]
# domains = [n for n in numbers if n % 2 == 0]
# print(domains)


# 💠Sets
# unquie_A = {1,2,3}
# unquie_B = {1,4,5}


# Updating the sets with multiple numbers
# unquie.add(4)
# unquie.update([5,6,6,7])
# unquie |= {8,9,0,7}
# print(unquie)

# removing the elements
# unquie.remove(4) #throws an error if value is missing
# unquie.discard(3) #remove if it exist and doesn't throws an error if value is missing
# unquie.pop() #remove all random so don't use it
# print(unquie)

# # dictonery comprehension
# user = {
#     "id" : 1,
#     "name" : "John",
#     "age" : 30,
#     "city": "Berlin"
# }

# user_str = {
#     u : v.upper()
#     for u, v in user.items()
#     if isinstance(v, str)
# }

# print(user_str)

# defining function
# def arguments(*args)
# def kwarguments(**kwarg)

# Calling above functions
# arguments(1,2,3)
# kwarguments(number1 = 1, number2 = 2 , number3 = 3)

# def sai(*args):
"""
this function returns the 
parameters:

arguments:

"""
#     return args

# Methods of writing functions
# Action function
# Validation function
# Transformation function
# Orchestrator function

# Action Function
# def write_log(message):
#     # Task: store application log messages in a file on drive C
#     with open(r"C:\Main\Python\app.log", "a") as file:
#         file.write(message + "\n")


# # Validation Function
# def is_valid_email(email):
#     return "@" in email and "." in email


# Transformation Function
# def clean_and_split_email(email):
# # Task: clean an email and split it into username and domain
# email = email.strip().lower()
# username, domain = email.split("@")
# return {
#     "username": username,
#     "domain": domain
# }


# We receive an email from a user
# We must check if it is valid
# If it is not valid, we log the problem
# If it is valid, we clean it and store structured information
# And we log what happened
# def process_user_email():


print("=" * 20)
