## HCF of 2 numbers

# a = int(input("please tell your first number :"))
# b = int(input("please tell your second number :"))

# if a>b:
#     for i in range(b,0,-1):
#         if a%i == 0 and b%i == 0:
#             print(f"HCF is {i}")
#             break
# else :
#     for i in range(a,0,-1):
#             if a%i == 0 and b%i == 0:
#                 print(f"HCF is {i}")
#                 break





## LCM of 2 numbers 

# a = int(input("please tell your first number :"))
# b = int(input("please tell your second number :"))

# if a>b:
#     for i in range(1,a+1):
#         if a*i%b == 0:
#             print(f"LCM is {a*i}")
#             break
# else :
#     for i in range(1,b+1):
#         if b*i%a == 0:
#             print(f"LCM is {b*i}")
            # break    




## HCF of 2 numbers

# a = int(input("please tell your first number :"))
# b = int(input("please tell your second number :"))

# hcf = 1
# for i in range(1,a+1):
#     if a%i == 0 and b%i == 0:
#         hcf = i
# print(f"hcf is : {hcf}")




## LCM of 2 numbers 

# a = int(input("please tell your first number :"))
# b = int(input("please tell your second number :"))

# if a>b :
#     for i in range(1,a+1):
#         if a*i%b == 0:
#             print(a*i)
#             break
# else :
#     for i in range(1,b+1):
#             if b*i%a == 0:
#                 print(b*i)
#                 break




## check wether a number is a perfect sqaure
## 16->4x4
##10-> no perfect sqaure
##n = 16

# n = int(input("enter your number :"))

# for i in range(1,n+1):
#     if i*i == n:
#         print(f"{n} is a perfect sqaure")
#         break
# else :
#     print(f"{n} is not a perfect number")




## 1028 -> 1+0+2+8 ->11

# n = int(input("enter n"))
# sum = 0

# while n>0:
#    lastDigit = n%10 
#    sum = sum+lastDigit
# print(sum)






## armstrong number ->>>

# n = int(input("enter your number"))

# power = len(str(n))
# sum = 0
# for i in str(n):
#     int(i) ** power
#     sum += int(i) ** power
# if sum == n:
#     print("armstrong number")
# else :
#     print("not a armstrong number")






## palindrom number ->>

