##assigment operators

##shorthand operators
##(+=, -=, *=, /=, //=. **=)

# sum = 0

# sum += 1
# sum += 2
# sum += 3
# sum += 4
# sum += 5
# print(sum)


##comparision operators
##comparision operators result will always be in boolean
##(==, !=, <, >, <=, >=)

# print(12 == 12.01)##false
# print(43 != 44)##true
# print(5<=6)##true
# print(45>=76)##false
# print(23 != 23)##false



##logical operators
##(and, or, not)

##and operators
##-> all the camoarision must be true, then only the result will be true
##-> if even a single comparision is false whole result will be false

# a = 10
# b = 20
# c = 30
# d = 29
# print(c>a and c>b and c>d)



## OR operators
##-> out of all the comparision if even a single comparision is true then the whole result is true
##->  if all the comparision is false then whole result is false

# print(12 != 12 or 34>56 or 78 != 78 or 34<67 ) ##-> result will be true bcz there is one comparision is true so whole result is true
# print(12 != 12 or 34>56 or 78 != 78 or 34>67 ) ##-> result will be false bcz all the comparision is false



##not operators 
##-> this converts true to false and false to true

print(12 == 12)##-> true 
print(not 12 == 12)##->false

print((not 12 != 45 or 12 == 45 or not bool(0)) or (23 == 23 and 45 != 34 and 34>89))##->true