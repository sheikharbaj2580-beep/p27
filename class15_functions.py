##function  



# a = 121

# copy = a
# rev = 0


# while a>0:
#     rev = rev*10+a%10
#     a =a//10

# if copy == rev:
#     print("palindrome")
# else:
#     print("not palindrome")


## the probelm is we cannot use this code for miltiple variables 
## it can be only work for (a).


## solution to this problem is function and lets see the syntex


##1. inbuild function
## eg--

# print()
# input()
# int()
# float()


## user defined function

# def hello():
#     print("hello how are you")



def palindrome(a):
    copy = a
    rev = 0

    while a>0:
        rev = rev*10+a%10
        a =a//10

    if copy == rev:
        print("palindrome")
    else:
        print("not palindrome")

a = 121
b = 235
c = 781
d = 565

palindrome(a)
palindrome(b)
palindrome(c)
palindrome(d)
