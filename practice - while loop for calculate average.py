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
    
    
