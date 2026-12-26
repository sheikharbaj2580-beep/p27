# ##accept an integer from the user and determine whether it is a Strong Number or not.

# n = int(input("please tell your number :-"))
# temp = n
# total = 0

# while temp>0:
#     digit = temp%10
#     fact = 1
#     for i in range(1,digit+1):
#         fact = fact*i
#     total = total+fact
#     temp = temp//10
# if total == n:
#     print("your number is  strong number")
# else:
#    print("your number is not a strong number")



# #find all the digits that are prime in a number

# n = int(input("enter your number :-"))
# found = False
# while n>0:
#     digit = n%10
#     if digit == 2 or digit == 3 or digit == 5 or digit == 7:
#         print(digit)
#         found = True
#     n = n//10  
    
# if not found:
#     print("there is no prime digit in number ")





##Write a Python program to find and display all prime numbers within a user-defined range.
##Problem Statement:-
##Accept two integers from the user representing the starting and ending values of a range. 
##Identify all prime numbers within the specified range and display them.

# start = int(input("enter the start of range :-"))
# end = int(input("enter the end of range :-"))

# if start>end:
#     print("invalid range! starting number must be smaller")
# else:
#     for i in range(start,end+1):
#         count = 0
#         for j in range (1,i+1):
#             if i%j == 0:
#                 count += 1
#         if count == 2:
#             print(i)
    


# ##print all the strong number in range 1 to N
n = int(input("enter start of range :-"))
m = int(input("enter end of range :-"))
found = False
for num in range(n,m+1):
    temp = num
    total = 0
    while temp>0:
        LastDigit = temp%10
        fact = 1
        for j in range(1,LastDigit+1):
            fact = fact*j
        total += fact
        temp = temp//10
    if total == num:
        print(num)
        found = True
if not found:
    print("there is no strong number in range")




     













    