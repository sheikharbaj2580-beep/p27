## Data structure --> Data Structure is a way of organizing, storing and managing data in a computer
## so that it can be accessed and modified efficiently. 

##1) LIst --> A List in Python is a built-in data structure used to store multiple items in a single variable. 

a = [12,13,14,15,26,37,40]
print(a)

## Superpowers of list 🕷️⚡


## Heterogenous nature
## a list can store anykind of data at the same time

a = [12,34.3,"hello",[1,2,3],True,(1,2,3),print("hello")]
print(a)

##Ordered -- - Lists maintain the order of elements.
             #- Every element has a specific index.
             #- Indexing starts from 0.

a = [10,20,30,40,50]
print(a[0])
print(a[0:3])

                                            
## mutable -- - Lists are mutable, which means their elements can be modified after creation.
              #- We can add, remove or update elements.

a = [10,20,3,40,50]
a[2] = 30
print(a)


## Duplicates 🚑🚑🚑
## List can store duplicate item

a = [12,12,12,12,12,12,12]
print(a)

## List traversing 
a = [10,20,30,40,50]

##Method 1 --> Traversing over elements

for i in a:
    print(i)


## Method 2 --> Iterating over index

for i in range(len(a)):
    print(f"{i} --> {a[i]}")


