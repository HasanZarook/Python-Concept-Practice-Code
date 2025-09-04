# -*- coding: utf-8 -*-
"""
Created on Thu May 19 14:08:33 2022

@author: User
"""
#%%
tup=1,2,3,4,5
tup1=(1,2,3,4,5)
tup2=(2,)
print tup,tup1,type(tup2)

#%%
tup=(a,b,c,d,e)
print tup[0]
print tup[1:3]
tup[0]='x'

#%%
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])

thistuple =("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

thistuple=("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[:4])

Thistuple=("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:])

#%%
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[-4:-1])

thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")

#%%
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)

#%%
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)

#%%
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
print(thistuple)

#%%
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
print(thistuple)

#%%
thistuple = ("apple", "banana", "cherry")
del thistuple
print(thistuple) 

#%%
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)
print(yellow)
print(red)

#%%
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)

#%%
fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits
print(green)
print(tropic)
print(red)

#%%
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)
    
#%%
thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
    print(thistuple[i])

#%%
thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
    print(thistuple[i])
    i = i + 1
    
#%%
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

#%%
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)

#%%
a=4
b=6
(a,b)=(b,a)
print(a,b)

#%%
def swap(a,b):
    return (b,a)

x,y=input("enter the values :").split()
(x,y)=swap(x,y)
print("values after swapping :",x,y)

#%%
a=['ITCL',2.0,6,[5,7]]
print (a[0],a[-1])

i=0
while i < 4:
    print (a[i])
    i+=1

#%%
a=[1,2,3]
b=[4,5,6]
print (a+b)
print([0]*4,a*3)
print (b[1:],b[:])

#%%
mylist=['a','b','c','d','e','f']
mylist[2]='x'
print (mylist)

mylist[1:3]=['c','g']
print (mylist)

del mylist[0]
print (mylist)

#%%


