import math

    
 
class Point:
        """ Point class for representing and manipulating x,y coordinates. """

        def __init__(self, initX, initY):
            """ Create a new point at the given coordinates. """
            self.x = initX
            self.y = initY

        def getX(self):
           return self.x

        def getY(self):
            return self.y

        def distanceFromOrigin(self):
            return ((self.x ** 2) + (self.y ** 2)) ** 0.5

        def distanceFromPoint(self, target):
            diffX = self.x - target.x
            diffY = self.y - target.y
            return math.sqrt(diffX**2 + diffY**2)
        
        def distanceFromSlope(self,target):
            diffX = self.x- target.x
            diffY = self.y - target.y
            return diffY / diffX

class Rectangle:     
    def __init__ (self,initX,initY, w, h):
        self.corner= Point(initX,initY)
        self.w = w
        self.h = h
        

    def perimeter(self):
        
        return self.w*2 + self.h*2

    def area(self):
        return self.w * self.h
    
def distance(point1, point2):
    xdiff = point2.getX() - point1.getX()
    ydiff = point2.getY() - point1.getY()

    dist = math.sqrt(xdiff**2 + ydiff**2)
    return dist

p = Point(4, 3)
q = Point(0, 0)
r = p.distanceFromPoint(q)
print(distance(p, q))
print(r)
print(p.distanceFromSlope(q))



#S = Rectangle(Point(7,2), 5, 6)
S = Rectangle(7,2, 5, 6)
print(S.area())
print(S.perimeter())
        
        
