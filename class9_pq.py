## take a integer from user and print hello world n times
# n = int(input("enter n :-"))
# for i in range(n):
#     print("helllo world")


## print natural number upto n
# n = int(input("enter n :-"))
# for i in range(1,n+1):
#     print(i)


##reverse for loop, print n to 1
# n = int(input("enter n :-"))
# for i in range(n,0,-1):
#     print(i)


##print table of n
# n = int(input("enter n :-"))
# for i in range(1,11):
#     print(f"{n}x{i} = {n*i}")




## print sum of n numbers  
# n = int(input("enter n :-"))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(f"your sum till {n} is : {sum}") 



##print factorial of number

n = int(input("enter n :-"))
fact = 1

for i in range(1,n+1):
    fact = fact*i
print(f"factorial of {n} is {fact}")