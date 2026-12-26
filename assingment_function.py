#1 Write a function `greet(name)` that returns a greeting for the given name.

# def greet(name):
#     return f"goom morning {name}"

# print(greet("arbaj"))


# #2 Write a function is_even(number) that returns True if the number is even and False otherwise.

# def is_even(number):
#     if number % 2 == 0:
#         return True
#     else:
#         return False
# print(is_even(86))



# #3 Write a function largest(a, b, c) that returns the largest of three numbers without using max().

# def largest(a,b,c):
#     if a>=b and a>=c:
#         return f"{a} is largest"
#     elif b>=a and b>=c:
#         return f"{b} is largest"
#     else:
#         return f"{c} is largest"

# print(largest(5,6,7))



#4 Write a function count_vowels(text) that returns the number of vowels in a string. 
#  It should count both uppercase and lowercase letters


# def count_vowels(text):
#     count = 0
#     for char in text:
#         if char in "aeiouAEIOU":
#             count += 1
#     return count

# print(count_vowels("arbaj"))



#5 Write a function `remove_duplicates(items)` that returns a new list without duplicates, keeping the original order.

# def remove_duplicates(items):
#     new_list = []
#     for i in items:
#         if i not in new_list:
#             new_list.append(i)
#     return new_list

# print(remove_duplicates([2,2,3,4,5,6,5,4,8,9]))



#6 Write a function word_frequency(sentence) that returns a dictionary showing how many times each word appears. 
# Ignore capitalization, and assume there's no punctuation.




#7 Write a function factorial(n) that returns the factorial of a non-negative integer using a loop.

def fact(n):
    fact = 1
    if n>0:
        for i in range(1,n+1):
            fact = fact*i
        return fact
    else:
        return "please enter non-negative integer number"

print(fact(5))

