##break - break statement stop the iteratiion of loop 
## ex:-

# for i in range (1,6):
#     if i == 3:
#         break
#     print("hii")
#     print("hello")
    



## continue :- skip the targeted value and continues the iteration
## ex:-

# for i in range(1,6):
#     if i == 3 :
#         continue
#     print("hello")

# for i in range (1,101):
#     if i % 2 != 0 :        ## even number 
#         continue
#     print(i)






## else is connected to break:- if break is not encountered , else will be executed
## prime number question :- 

# approach 1:- 

# n = int(input("enter an input:- "))
# count = 0

# for i in range(1,n+1):
#     if n % i == 0:
#         count += 1

# if count == 2:
#     print(f"{n} is a prime number")

# else:
#     print(f"{n} is a composite number")





##approach 2:-
# n = int(input("enter N :-"))

# for i in range(2,n//2+1):
#     if n%i == 0:
#         print("your number is composite")
#         break
# else :
    # print("your number is prime")






