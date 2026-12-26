#operators

a = 12
b = 30

#arithmatic operators

#these operators usd between numbers
#(=,-,*,/,//,%,**)

print(a+b)
print(a-b)
print(a*3)

print(13.2*5)
print(30/6)#basic division will always give you answer in float
print(int(30/6))#type conversion

print(30//6)#this will automatically change your data type into integer

# %-> this operator will give you remainder
print(26%5)

# **-> this operator is used for power calculation
print(12**2)




# take input of 3 numbers - principle , rate, time
#calculate there simple intrest
#also calculate the copound intrest
p =int(input("enter your principle amount:"))
r = float(input("enter your rate of intrest : "))
t = int(input(" enter your time in years :"))

si = (p*r*t)/1000
ci = (p*(1+(r/100))**t)-p

print(f"ypur simple intrest is {si}")
print(f"your compound intrest is { ci}")
