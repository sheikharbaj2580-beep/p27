##Write a Python program to input the three sides of a triangle and check whether the given sides
## can form a valid triangle or not.

# a = int(input("enter first side of triangle :-"))
# b = int(input("enter the second side of triangle :-"))
# c = int(input("enter the third side of traingle :-"))

# if (a+b>c and b+c>a and a+c>b):
#     print("these sides can form a valid triangle")
# else:
#     print('invalid triangle')





#Write a Python program to calculate the electricity bill based on the number of units consumed.
#Use the following rates:
# Up to 100 units: ₹5 per unit
# 101 to 200 units: ₹7 per unit
# Above 200 units: ₹10 per unit

# unit = int(input("enter unit :-"))

# if unit>0 and unit<=100:
#     bill = unit*5
# elif unit>100 and unit<=200:
#     bill = unit*7
# else :
#     bill = unit*10

# print(f"electricity bill is {bill}rs")


# if bill>2000:
#     discount = bill*0.10
# else :
#     discount = 0

# print(f"total bill is : { bill}")
# print(f"discount : {discount}")
# print(f"final bill is : {bill-discount}")







##Write a program to input Cost Price and Selling Price and calculate whether 
##there is a profit, loss, or no profit and no loss.


# costPrice = int(input("enter cost price of product :-"))
# sellingPrice = int(input("enter selling price :-"))

# if costPrice<sellingPrice :
#     profit = sellingPrice - costPrice
#     print(f"there is {profit}rs of profit")
# elif costPrice>sellingPrice:
#     loss = costPrice - sellingPrice 
#     print(f"there is {loss}rs of loss")
# else:
#     print("no profit and no loss")






## Write a Python program to input a character and check whether it is a vowel or a consonant.

# char = input("enter a single alphabat :-")

# # if char == "a" or char == "e" or char == "i" or char == "o" or char == "u": ##1st method
# if char in "aeiou" or char in "AEIOU": ## 2nd method
#     print("vowel")
# else:
#     print("consonant")





##Write a Python program to input a number and check whether it is a three-digit number

# n = int(input("Enter a number: "))

# if n>=100 and n<=999 or n>= -999 and n<= -100:
#     print(f"{n} is a three-digit number.")
# else:
#     print(f"{n} is not a three-digit number.")   





##Write a Python program to input a student's marks and assign a grade according to the
##following conditions:
## 90–100: Grade A
## 80–89: Grade B
## 70–79: Grade C
## 60–69: Grade D
## Below 60: Fail
## Marks outside 0–100: Invalid Marks

# marks = float(input("enter your marks :- "))

# if marks<0 or marks>100:
#     print("invalid marks")
# elif marks>=90:
#     print("grade A")
# elif marks>=80:
#     print("grade B")
# elif marks>=70:
#     print("grade C")
# elif marks>=60:
#     print("grade D")
# else:
#     print("fail")







# a = int(input("enter first number :-"))
# op = input("enter operator :-")
# b = int(input("enter second number :-"))

# if op =="+" :
#     print(a+b)

# elif op == "-":
#     print(a-b)

# elif op == "*":
#     print(a*b)

# elif op == "/":
#     if b == 0:
#         print("cannot devide by zero")
#     else:
#         print(a/b)

# elif op == "%":
#     print(a%b)

# else:
#     print("invalid operator")






##Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

# n = int(input("enter N :-"))

# count = 0
# for i in range(1,n+1):
#     if(i%3 == 0):
#         count += 1
# print(f"the numbers from 1 to N divisible by 3 is : {count} times") 




##Take an integer N as input and print the square of each number from 1 to N
# n = int(input("enter N :-"))

# for i in range(1,n+1):
#     print(i**2)





##Take an integer N as input and calculate the sum of all even numbers from 1 to N.

# n = int(input("enter N :-"))
# sum = 0
# for i in range(1,n+1):
#     if(i%2 ==0):
#         sum += i
# print(f"sum of all even numbers from 1 to N is : {sum}")







##Take an integer N as input and calculate the sum of cubes of numbers from 1 to N.
# n = int(input("enter N :-"))
# sum = 0

# for i in range(1,n+1):
#     q = i**3
#     sum += q
# print(f"sum cubes of each number from 1 to N is: {sum}")





##Take an integer N as input and calculate its factorial.

# n = int(input("enter N :-"))

# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(f"factorial of number {n} is: {fact}")






##print sum of all even and odd numbers in range seperately
# 
# n = int(input("enter N :-"))
# evenSum = 0
# oddSum = 0 

# for i in range(1,n+1):
#     if i%2 == 0:
#         evenSum += i
#     else :
#         oddSum += i
# print(f"sum of even number is : {evenSum}")
# print(f"sum of add numbers is : {oddSum}")





## print all the number which are either divisble by 3 or 5 

# n = int(input("enter N :-"))

# for i in range(1,n+1):
#     if i%3 == 0 or i%5 == 0 :
#         print(i)




## print all the factors of the number
# n = int(input("enter N :-"))

# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)




##print sum of all factors of the number
# n = int(input("enter N :-"))

# sum = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         sum += i
# print(f"sum of all factors of the number : {sum}")




## take input of a number from user and check if it is perfect number or not
# n = int(input("enter N :-"))
# sum = 0
# for i in range(1,n):
#     if n%i == 0:
#         sum += i
# if sum == n:
#      print("it is a perfect number")
# else :
#      print("it not a perfect number")    





##seperate each digit from number and print it on new line
# n = int(input("enter N :-"))
# while n>0:
#     lastDigit = n%10
#     print( lastDigit)
#     n = n//10


## reverse a number

# n = int(input("enter N :"))
# rev = 0
# while n>0:
#     digit = n%10
#     rev = rev*10+digit
#     n = n//10
# print(f"reverse of number : {rev}")





##Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

# n = int(input("enter N :-"))
# count = 0
# for i in range(1,n+1):
#     if i%3 == 0:
#         count  += 1
# print(f"count of numbers which is divisible by 3 between 1 to {n} is : {count}")





## take N numbers as input and determine the largest number among them.


# n = int(input("how many numbers do you want as a input?? :"))

# largest = float('-inf')

# for i in range(n):
#     num = int(input("enter a number"))
#     if num > largest:
#         largest = num
# print(f"largest among them is : {largest}"






## Take an integer N as input and count how many numbers from 1 to N
## are divisible by both 3 and 5 (multiples of 15).

## Example:
## Input: 35
## Output: 2
## (Explanation: The numbers are 15 and 30. Total count = 2)


# n = int(input("enter a number :-"))
# count = 0
# for i in range(1,n+1):
#     if i%3 == 0 and i%5 == 0:
#         count += 1
# print(f" {count} numbers from 1 to N is divisible by 3 and 5 both")
        






##Take an integer N as input and calculate the sum of all odd numbers
##from 1 to N.

# n = int(input("please tell your number :-"))
# odd_sum = 0

# for i in range(1,n+1):
#     if i%2 != 0:
#         odd_sum += i
# print(f"sum of all odd numbers from 1 to N : {odd_sum}")






##Take a string as input and count how many vowels (a, e, i, o, u)
##are present in it.
##Check both lowercase and uppercase vowels without using any
##string functions.

##Example:
##Input: "AbhiSHEK"
##Output:
##Total vowels: 3  (A, i, E)


# string = input("enter your string :-")
# vowels_count = 0
# for char in string:
#     if char == "a" or char == "e" or char == "i" or char == "o" or char == "u" or char == "A" or char == "E" or char == "I" or char == "O" or char == "U":
#         vowels_count += 1
# print(f"vowels in string : {vowels_count}")





## Take a string and a target character as input from the user.
## Count how many times that character appears in the string using a loop.
## (Do not use any built-in functions)

## Example:
## Enter string: banana
## Enter character to search: a
## Output:
## 'a' appears 3 times

# string = input("enter your string :-")
# target = input("please tell your target :-")
# count = 0

# for char in string:
#     if char == target:
#         count += 1
# print(f"for the {count} times {target} appears in the string")





## Take an integer N as input and calculate the sum of all
## numbers from 1 to N that are divisible by 7.

## Example:
## Input: 30
## Output: 70
## (Explanation: 7 + 14 + 21 + 28 = 70)


# n = int(input("please tell your number :-"))
# sum = 0

# for i in range(1,n+1):
#     if i%7 == 0:
#         sum += i
# print(f"sum of all numbers from 1 to N divisible by 7 is : {sum}")





##strong number 
# n = int(input("plaese tell your number :-"))

# temp = n
# sum = 0

# while temp>0:
#     digit = temp%10
#     fact = 1
#     for i in range(1,digit+1):
#         fact = fact*i
#     sum = sum+fact
#     temp = temp//10
# if sum == n:
#     print("it is strong number ")
# else:
#     print("it is not strong number ")


##accept an integer from user and determine whether it is a armstrong number or not 

# n = int(input("please tell your number :-"))
# temp = n
# total = 0
# power = len(str(n))

# while temp>0:
#     digit = temp%10
#     total = total+digit**power
#     temp = temp//10
# if total == n:
#     print(" it is  a armstrong number")
# else :
#     print(" it is not a armstrong")


# # #Write a Python program to find and display all prime numbers within a user-defined range.
# # #Problem Statement:-
# # #Accept two integers from the user representing the starting and ending values of a range. 
# # #Identify all prime numbers within the specified range and display them.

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

# ##aproach2
# # n = int(input("please tell your number :-"))
# # temp = n
# # count = 0

# # while temp>0:
# #     digit = temp%10
# #     count += 1
# #     temp = temp//10
# # temp = n
# # sum = 0
# # while temp>0:
# #     digit = temp%10
# #     sum += digit**count
# #     temp = temp//10
# # if sum == n:
# #     print("armstrong ")
# # else :
# #     print("not armstrong")



## find the maximum of list and second maximum of list with their position
# a = [20,30,40,100,50,10,20,70,60,70,80,800]
# largest = a[0]
# second_largest = a[0]
# index = 0
# index2 = 0

# for i in range(len(a)):
#     if a[i]>largest:
#         second_largest = largest
#         largest = a[i]
#         index2 = index
#         index = i
#     elif a[i]>second_largest and a[i] != largest:
#         second_largest = a[i]
#         index2 = i
# print(f"largest element is {largest} at {index} index and second largest element is {second_largest} at {index2}")




## check whether the list is sorted or not
# a = [10,20,30,40,50]
# for i in range(len(a)-1):
#     if a[i]>a[i+1]:
#         print("your list is not sorted")
#         break
# else:
#     print("your list is sorted")




## shift all element one position to the left. with the first element moving to the end


# a = [10,20,30,40,50]

# for i in range(len(a)-1):
#     a[i], a[i+1] = a[i+1], a[i] 
# print(a)




## shift all element one position to the right. with the last element moving to the first

# a = [10,20,30,40,50]

# for i in range(len(a)-1,0,-1):
#     a[i],a[i-1] = a[i-1],a[i]
# print(a)




## rorate all element to the left for n times


# n = int(input("how many times do you want to rorate :-"))
# a = [10,20,30,40,50]
# for i in range(n):
#     for i in range(len(a)-1):
#         a[i], a[i+1] = a[i+1], a[i] 
# print(a)


## reverse all element of list
# a = [10,20,30,40,50]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)


## reverse all element of list withoud using any space
# a = [10,20,30,40,50]
# b = len(a)-1
# for i in range(len(a)//2):
#     a[i],a[b] = a[b],a[i]
#     b = b-1
# print(a)


## linear search -- search for a given element by checking each element one by one

# a = [20,34,65,35,78,21,355,89,65,43,135,56]
# target = 135

# for i in range(len(a)):
#     if a[i] == target:
#         print(f"{target} found at index {i}")
#         break
# else:
#     print("no such alement exist")



## Binary search --- efficiently search for an element in a sorted lis by using 
# devide-and-conquer aproach

# a = [20,34,65,35,78,21,355,89,65,43,135,56]
# a.sort()
# target = 21
# start = 0
# end = len(a)-1
# mid = (start+end)//2

# while start<=end:
#     if a[mid] == target:
#         print(f"element found at {mid}")
#         break
#     elif target > a[mid]:
#         start = mid+1
#         mid = (start+end)//2
#     elif target < a[mid]:
#         end = mid-1
#         mid = (start+end)//2
# else:
#     print("no such alement exist")





## Bubble sort -- sort the list repeatedly swapping adjacent element if 
# they are in the wrong order

# a = [20,34,65,35,78,21,355,89,65,43,135,56]
# for j in range(len(a)-1):
#     for i in range(len(a)-1-j):
#         if a[i]>a[i+1]:
#             a[i],a[i+1] = a[i+1],a[i]
# print(a)





# selection sort -- sort the list by selecting smallest element in each pass 
# and placing it in the correct position






# Q1. List Creation
# Create a list containing 10 numbers. Print:
# - The complete list.
# - The first element.
# - The last element.
# - The length of the list.

# a = [10,20,30,40,50,60,70,80,90,100]

# print(a)
# print(a[0])
# print(a[len(a)-1])
# print(len(a))



# # Q2. Sum and Average
# # Create a list of 10 numbers. Calculate the sum and average without using the built-in sum() function.

# a = [29,23,56,76,43,23,67,87,78,70]

# sum = 0
# for i in range(len(a)):
#     sum = sum + a[i]

# average = sum/len(a)
# print(sum)
# print(average)


# # Q3. Even and Odd Numbers
# # Given a list of integers, print all even and odd numbers separatel

# a = [12, 7, 24, 9, 15, 32, 41, 18, 5, 20]
# even = []
# odd = []

# for i in range(len(a)):
#     if a[i]%2 == 0:
#         even.append(a[i])
#     else:
#         odd.append(a[i])
# print(even)
# print(odd)



# # Q4. Maximum and Minimum
# # Find the largest and smallest elements in a list without using max() or min()

# a = [45, 12, 89, 34, 76, 23, 91, 8, 56]

# maximum = a[0]
# minimum = a[0]

# for i in range(len(a)):
#     if a[i] > maximum:
#         maximum = a[i]
#     elif a[i] < minimum:
#         minimum = a[i]
# print(maximum)
# print(minimum)


# Q5. Reverse a List
# Reverse a list without using the reverse() method or slicing ([::-1]).

# a = [10, 20, 30, 40, 50]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)


# Q6. Search an Element
# Take a number from the user and check whether it exists in the list.
# If found, print its index. Otherwise, print "Element not found"

# a = [15, 25, 35, 45, 55, 65, 75, 85]

# n = int(input("enter the number that you want to find :-"))

# for i in range(len(a)):
#     if a[i] == n:
#         print(f"element found at index {i}")
#         break
# else:
#     print("element not found")


# # Q7. Remove Duplicates
# # Given:
# # numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# # Create a new list containing only unique elements.

# a = [10, 20, 10, 30, 20, 40, 50, 30]

# unique_list = []
# for i in a:
#     if i not in unique_list:
#         unique_list.append(i)
# print(unique_list)



# Q8. Second Largest Element
# Find the second-largest distinct element in a list without using sort(), max(), or min().


# a = [10, 50, 20, 80, 40, 80]
# largest = a[0]
# s_largest = a[0]

# for i in range(len(a)):
#     if a[i]>largest:
#         s_largest = largest
#         largest = a[i]
#     elif a[i]>s_largest and a[i] != largest:
#         s_largest = a[i]

# print(s_largest)

# # Q9. Separate Positive and Negative Numbers
# # Given:
# # numbers = [10, -5, 20, -8, 0, 15, -3]
# # Create three separate lists:
# # - Positive numbers
# # - Negative numbers
# # - Zeros

# a = [10, -5, 20, -8, 0, 15, -3]
# positive = []
# negative = []
# zero = []

# for i in a:
#     if i > 0:
#         positive.append(i)
#     elif i < 0:
#         negative.append(i)
#     else:
#         zero.append(i)
# print(positive)
# print(negative)
# print(zero)



# Q10. Find Common Elements
# Given:
# a = [10, 20, 30, 40, 50]b = [30, 40, 50, 60, 70]
# Find all elements present in both lists without using sets.


# a = [10, 20, 30, 40, 50]
# b = [30, 40, 50, 60, 70]
# common = []
# for i in a:
#     if i in b and i not in common:
#         common.append(i)
# print(common)
    