# def brother(name):
#     print(f"hello! your name is {name}")

# brother("Harsh")




## parameters and argument ---

## you can have multiple argument and parameters
# def addition(a,b,c):
#     print(f"your sum is {a+b+c}")

# addition(13,13,14)
# addition(12,12,16)
# addition(12,14,14)


## types of argument/parameters

##1) positional argument

# def info(name,age,mob,email):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your mob is {mob}")
#     print(f"your email is {email}")

## situation1 - you have to provide age before name

         ##----you have default/keyword argument
# info(age = 19, name = "shekh arbaj", mob = 6205020754, email = "sheikharbaj2580@gmail.com")
         ##--- you cannot use any positional argument after using keyword argument 




# def info(name,age,email, mob = None):##after default parameters you cannot use normal parameters
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your email is {email}")
#     print(f"your mob is {mob}")
# ##situation2 -> you dont have the mob number of one student

# ## there you can use default parameters
# info("shekh arbaj", 19, "sheikharbaj2580@gmail.com", )



##stack memory --> it follow lifo (last in first out)
# def peter1():
#     peter2()
#     print("peter1")

# def peter2():
#     peter3()
#     print("peter2")

# def peter3():
#     peter4()
#     print("peter3")

# def peter4():
#     print("peter4")

# peter1()





#return keyword 

# def hello():
#     print("how are you")
#     return "what is your name"

# print(hello())




## print numbers from 1 to 500

##1-> you cannot use for and while loop
##2-> you cannot write print statement 500 times


def numbers(n):
    if n > 500:
        return None
    print(n)
    numbers(n+1)

numbers(1)

## print numbers from 500 to 1
def numbers(n):
    if n > 500:
        return None
    numbers(n+1)
    print(n)

numbers(1)