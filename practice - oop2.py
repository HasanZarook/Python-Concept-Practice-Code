

class coordinate():
    def __init__(zrk,x,y):
        zrk.x=x
        zrk.y=y
        
    def distance(zrk,other):
        x_diff_sq = (zrk.x - other.x)**2
        y_diff_sq = (zrk.y - other.y)**2
        return (x_diff_sq + y_diff_sq)**0.5
    
    def __str__(zrk):
        return ("<" +str(zrk.x)+ "," +str(zrk.y)+ ">")
    
    def __add__(zrk,other):
        return (zrk.x + other.x)
    
  
    
c=coordinate(3,4)
origin=coordinate(5,6)
print(c.distance(origin))
print(coordinate.distance(c, origin))
print(c)
print(origin)
print(type(c))
print(coordinate)
print(type(coordinate))
print(isinstance(c,coordinate))
print(isinstance(origin,coordinate))
print(c+origin)
