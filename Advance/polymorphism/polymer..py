'''
class car:
    def move(self):
        print("drive!")
class boat:
    def move(self):
        print("sail!")
class plane:
    def move(self):
        print("fly!")
car1=car()
boat1=boat()
plane1=plane()
for x in(car1,boat1,plane1):
    x.move()


class shape:
    def area(self):
        return"undefined"
class rectangle(shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius**2
shapes=[rectangle(2,3),circle(4)]
for shape in shapes:
    print(f"area:{shape.area()}")


class animal:
    def sound(self):
        return"some generic sound"
class dog(animal):
    def sound(self):
        return"bark"
class cat(animal):
    def sound(self):
        return"meow"
animals=[dog(),cat(),animal()]
for x in animals:
    print(x.sound())
'''