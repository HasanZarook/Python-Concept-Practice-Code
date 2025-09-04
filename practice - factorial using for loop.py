a=int(input("Enter the number which you want the factorial : "))
factorial=1
for i in range(1,a+1):
    factorial= factorial * i
print("the factorial is" ,a, "is",factorial)