##Take 3 int inputs from user and check and print the result.
	##all are equal
	##any of two are equal
	##no numbers are equal

# a = int(input("enter your first number :"))  
# b = int(input("enter ypur second number :"))
# c = int(input("enter your third number :"))

# if a == b == c:
#     print("all the numbers are equal")
# elif a == b or b == c or c == a:
#     print("any of two numbers are equal")
# else:
#     print("every number is defferent")






##Accept the gender from the user as char and print the respective greeting message
# gender = (input("tell your gender in M or F:-"))

# if gender == "M":
#     print("good morning sir")
# else:
#     print("good morning mam")







##Extend the previous program and handle the wrong inputs.
      ##Print Good Morning sir for input m or M & Good morning Maam for input F or f 
      ##else print Wrong Input


# gender = (input("what is your gender:-"))

# if gender == "M" or "m":
#     print("good morning sir")
# elif gender == "F" or "f":
#     print("good morning mam")
# else:
#     print("wrong input")






##Accept name and age from the user. Check if the user is a valid voter or not.
##       Vaid - Hello Shery, You are a valid voter.
##       Invalid - Sorry Shery, you can't cast the vote.
## Part 2 - Print after how many years the user will be eligible


# name = input("what is your name??" )
# age = int(input("what is your age?? "))
# newAge = 18 - age
# if age >=18:
#     print(f"hello {name},  you are eligible for voting")
# else:
    # print(f"sorry {name}, you can't cast vote. after {newAge} year you will be eligible ")






## Accept a year and check if it a leap year or not


# year = int(input("enter the year:-"))

# if (year % 100 != 0 and year%4 == 0) or (year%400 == 0):
#     print("leap year")
# else:
#     print("its not a leap year")




    ## take hour (0-23) from the user and print a greeting

# hour = int(input("enter the hour (0-23) :-"))
# if hour<0 or hour>23:
#     print("invalid hour")
# elif hour>=5 and hour<=11:
#     print("good morning")
# elif hour>=12 and hour<=16:
#     print("good afternoon")
# elif hour>=17 and hour<=20:
#     print("good evening ")

# else:
#     print("good night")






##take three numbers from user and print the largest one without using max()
## if all are equal . print that all are equal

# a = int(input("enter first number"))
# b = int(input("enter second number"))
# c = int(input("enter third number"))

# if a == b == c:
#     print("are numbers are equal")
# elif a == b or b == c or c ==a:
#     print("any of two numbers are equal")
# elif a>b and a>c:
#     print(f"{a} is largest")
# elif b>a and b>c:
#     print(f"{b} is largest")
# else:
#     print(f"{c} is largest")







userName = input("enter your username")
password = input("enter your password")

if ( userName != " admin" ):
    print("user not found")
elif ( userName == "admin " and password != "1234"):
    print("incorrect password")
elif (userName == "admin" and password == "1234"):
    print("both correct")






