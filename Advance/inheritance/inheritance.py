'''
class animal:
    def speak(self):
        print("animal speaking")
class dog(animal):
        def bark(self):
            print("dog barking")
d=dog()
d.bark()
d.speak()


class rectangle:
    def rec_area(self,length,breadth):
        area=length*breadth
        print("area of rectangle:",area)
class square(rectangle):
    def squ_area(self,side):
        area=side*side
obj=square()
obj.rec_area(10,20)
obj.squ_area(12)


class parent1:
    def func1(self):
        print("this is function 1")
class parent2:
    def func2(self):
        print("this is function 2")
class child(parent1,parent2):
    def func3(self):
        print("this is function 3")
ob=child()
ob.func1()
ob.func2()
ob.func3()

#multiple inhe.
class calculation1:
    def summation(self,a,b):
        return a+b
class calculation2:
    def multiplication(self,a,b):
        return a*b
class derived (calculation1,calculation2):
    def divide(self,a,b):
        return a/b
d=derived()
print("add is",d.summation(12,2))
print(d.multiplication(10,20))
print(d.divide(10,20))


class rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("area of rectangle:",area)
class square:
    def squ_area(self,side):
        area=side*side
        print("area of square",area)
class triangle(rectangle,square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
obj=triangle()
obj.rec_area(10,20)
obj.squ_area(12)
obj.tri_area(12,25)\


class animal:
    def speak(self):
        print("animal speaking")
class dog(animal):
    def bark(self):
        print("dog barking")
class dogchild(dog):
    def eat(self):
        print("eating bread...")
d=dogchild()
d.bark()
d.speak()
d.eat()


class rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("area of rectangle:",area)
class square:
    def squ_area(self,side):
        area=side*side
        print("area of square:",area)
class tringle(square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of tringle:",area)
obj=tringle()
obj.rec_area(10,20)
obj.squ_area(12)
obj.tri_area(12,25)


#heirachical inhe.
class parent:
    def func1(self):
        print("this is function 1")
class child(parent):
    def func2(self):
        print("this is function 2")
class child2(parent):
    def func3(self):
        print("this is function 3")
obj=child()
obj.func1()
obj.func2()
obj2=child2()
obj2.func3()
obj2.func1()


class rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("area of rectangle:",area)
class square(rectangle):
    def squ_area(self,side):
        area=side*side
        print("area of square:",area)
class tringle(rectangle):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of tringle")
ob=square()
ob.squ_area(4)
ob.rec_area(2,4)
ob2=tringle()
ob2.tri_area(4,5)
ob.rec_area(2,8)


#hybrid inhe.
class rectangle:
    def rec_area(self,height,width):
        area=height*width
        print("area of rectangle:",area)
class square:
    def squ_area(self,side):
        area=side*side
        print("area of square:",area)
class tringle(rectangle,square):
    def tri_area(self,length,breadth):
        area=0.5*length*breadth
        print("area of tringle:",area)
class circle(tringle):
    def cir_area(self,radius):
        area=3.14*radius*radius
        print("area of circle:",area)
obj=circle()
obj.rec_area(10,20)
obj.squ_area(5)
obj.tri_area(12,23)
obj.cir_area(3)
'''

