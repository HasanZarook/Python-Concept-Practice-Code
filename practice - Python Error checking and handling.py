# amount = 10000
# if(amount > 2999)           #syntax error, colon missed
# print("You are eligible")   

# # initialize the amount variable
# marks = 10000
# # perform division with 0
# a = marks / 0
# print(a)            #zero division error

# try: 
#     a = 10
#     b = 0 
#     c = a/b     #zero division error
# except: 
#     print("Can't divide with zero")
    
# prnt("Hello World")     #name error

# l1=[1,2,5,8,9]
# l2=[1,5,6,'hello']
# l1[1]=100
# print(l1)
# del l[2]   #name error

# try:
#   l1=[1,2,5,8,9]
#   l2=[1,5,6,'hello']
#   l1[1]=100
#   print(l1)
#   del l[2]  
# except:
#     print("The name l isn't defined in this code ")

# l10 = [1,2,6,7,4,5,7,8,6,3]
# l11 = [1,2,6,7,4,5,7,8,6,3,1000]
# ## numpy operations
# np.mean(l11)
# np.median(l11)
# np.std(l11)         #name error name np is not defined

# try: 
#     a = int(input("Enter a:")) 
#     b = int(input("Enter b:")) 
#     c = a/b 
#     print(a/b) 
# # Using Exception with except statement. If we print(Exception) it will return exception class
 
# except Exception: 
#     print("can't divide by zero") 
#     print(Exception) 
# else: 
#     print("Hi I am else block") 

# try: 
#     a=10/1
#     print(c) #this c is the reason of name error because we difined that name
# except ArithmeticError: 
#     print("Arithmetic Exception") 
# except NameError:
#     print("HH") 
# else: 
#     print("Successfully Done") 

# try: 
#     a=10/1
#     print(a) 
# except ArithmeticError: 
#     print("Arithmetic Exception") 
# except NameError:
#     print("HH") 
# else: 
#     print("Successfully Done") #there is no error


# try: 
#     a=10/0 #this zero division cause the arithmatic error
#     print(a) 
# except ArithmeticError: 
#     print("Arithmetic Exception") 
# except NameError:
#     print("HH") 
# else: 
#     print("Successfully Done")

# def fun(a):
#     if a < 4:             #name error
# # throws ZeroDivisionError for a = 3
#         b = a/(a-3)
# # throws NameError if a >= 4
#     print("Value of b = ", b)
# try:
#     fun(3)        #if we change the values less than 4 and except 3 it will not give any error
#     fun(5)
# except ZeroDivisionError:
#     print("ZeroDivisionError Occurred and Handled")
# except NameError:
#     print("NameError Occurred and Handled")


# try: 
#     fileptr = open("file2.txt","r") 
#     try: 
#         fileptr.write("Hi I am good") 
#     finally: 
#         fileptr.close() 
#         print("file closed") 
# except: 
#     print("Error")


# try: 
#     age = int(input("Enter the age:")) 
#     if(age<18): 
#         raise ValueError 
#     else: 
#         print("the age is valid") 
# except ValueError: 
#     print("The age is not valid")


# try: 
#     a = int(input("Enter a:")) 
#     b = int(input("Enter b:")) 
#     if b == 0: 
#         raise ArithmeticError 
#     else: 
#         print("a/b = ",a/b) 
# except ArithmeticError: 
#     print("The value of b can't be 0")

# class Error(Exception):
#     pass
# class ValueTooSmallError(Error):
#     pass
# class ValueTooLargeError(Error):
#     pass

# number = 10
# while True:
#     try:
#         i_num = int(input("Enter a number: "))
#         if i_num < number:
#             raise ValueTooSmallError
#         elif i_num > number:
#             raise ValueTooLargeError
#         break
#     except ValueTooSmallError:
#         print("This value is too small, try again!")
#         print()
#     except ValueTooLargeError:
#         print("This value is too large, try again!")
#         print()
# print("Congratulations! You guessed it correctly.")

# x = 10
# assert x > 0      #assertion error
# print('x is a positive number.')

# x = 0         #assertion error
# assert x > 0, 'Only positive numbers are allowed'
# print('x is a positive number.')

# def square(x):
#  assert x>=0, 'Only positive numbers are allowed'
#  return x*x
# n = square(2) # returns 4
# n = square(-2) # raise an AssertionError
# print(n)

# def square(x):
#     assert x>=0, 'Only positive numbers are allowed'
#     return x*x
# try:
#     square(-2)
# except AssertionError as msg:
#     print(msg)

# def avg(marks):
#     assert len(marks) != 0,"List is empty."
#     return sum(marks)/len(marks)
# mark2 = [55,88,78,90,79]
# print("Average of mark2:",avg(mark2)) #if it is only one available it will give answer
# mark1 = []
# print("Average of mark1:",avg(mark1)) #it will occur assertion error that is list is empty



































