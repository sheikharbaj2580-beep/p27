## print list elements in reverse order
# a = [20,10,30,40,30,10,20]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)




## check whether the list is pallindrome or not
# a = [20,10,30,40,30,10,20]
# b = []
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# if a == b:
#     print("pallindrome list")
# else:
#     print("not pallindrome list")




a = [20,10,30,40,30,10,20]
is_pallindrome = True
for i in range(len(a)-1,-1,-1):
    if a[i] != a[len(a)-1-i]:
        is_pallindrome = False
        break
if is_pallindrome:
    print("pallindrome")
else:
    print("not pallindrome")

   








