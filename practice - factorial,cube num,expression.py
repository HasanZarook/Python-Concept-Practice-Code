
def fact(n):
    if n==1:
        return n
    else:
        return (n*(fact(n-1)))
        
def cube(n):
    return n*n*n 


def ExpressionDepth(a):
    con =0
    for i in a:
        
        if (i== "+" or "-" or "*" or "/") :
            con+=1
        
    return con
    
     
        
factNum = int(input("Enter the number for factorial :"))
print(fact(factNum))

cubeNum = float(input("Enter the float or int number for cube :"))
print(cube(cubeNum))

exp = str(input("enter the epression"))
print(ExpressionDepth(exp))
