#Lab6 task 1------------------------------------------------
#%%
x=int(input('enter the number 1:'))
y=int(input('enter the number 2:'))
if (y==x*x*x):
    print(y,'is cube of', x)
else:
    print(y,'is not cube of',x)
#%%
    
#lab6 task 2------------------------------------------------
M=int(input('enter your maths marks:'))
E=int(input('enter your english marks:'))
S=int(input('enter your science marks:'))
avg=(M+E+S)/3
print('average:',avg)
if (avg>75):
    print('you are above standard')
    print('Admission granted')
else:
    print('Admission not granted')
    
#lab6 task 3------------------------------------------------
sal=float(input('input your salary:'))
sca=float(input('input your scale:'))
if (sca>16):
    bonus=sal*40/100
    totalsalary=(sal+bonus)
    print('your total salary is:',totalsalary)
elif(sca<=16):
    bonus=sal*20/100
    totalsalary=(sal+bonus)
    print('your total salary is:',totalsalary)
    
#lab6 task 4------------------------------------------------
x=int(input('enter your marks:'))
if(x>=80):
    print('your grade is A')
elif(x>=70):
    print('your grade is B')
elif(x>=60):
    print('your grade is C')
elif(x>=50):
    print('your grade is D')
elif(x<50):
    print('your grade is F')

#lab7 task 1------------------------------------------------
count=0
while (count<5):
 print("pakistan")
 count+=1

#lab7 task 2------------------------------------------------
x='y'
while (x=='y'):
    x=(input("Do you want any order y/n?"))
    print("this is the order menu")
    print('''
          1.pizza M/L 250rs/500rs
          2.burger 350rs
          3.zinger paratha 150rs
          4.lava cake 120rs
          5.cold coffee 70rs
          ''')
print("thank you for choosing our restaurant")

#lab7 task 3------------------------------------------------
count=int(input("Enter the amount of  number to calculate the average"))
x=1
sum=0
while(x<=count):
    print("Enter the number:",x)
    n=int(input())
    sum=sum+n
    x+=1
average=sum/count
print("average is",average)
    
#lab8 task 1------------------------------------------------   
i=int(input("enter the number which table do you want? : "))
for j in range(1,21):
    print(i, "*" ,j, "=" ,i*j) 

#lab8 task 2------------------------------------------------
a=int(input("Enter the number which you want the factorial : "))
factorial=1
for i in range(1,a+1):
    factorial= factorial * i
print("the factorial is" ,a, "is",factorial)

#lab8 task 3------------------------------------------------
i=int(input("enter the number :"))
for i in range(i,20):
    if i < 0 :
        continue
    print(i)
    break

#lab8 task 4------------------------------------------------
i=int(input("Enter the number :"))
for i in range(i,20):
    if i % 2 == 1:
        break
    print("this number is even",i)
    
#lab8 task 5------------------------------------------------
for i in range(5):
    for j in range(4):
        print("*",end=" ")
    print()

#lab8 task extra--------------------------------------------
for i in range(6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
   