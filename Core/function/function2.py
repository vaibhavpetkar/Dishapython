'''
def fun():
    print("inside function")
    print("hello")
fun()


#parameterzied function
def evenodd (x):
    if x % 2==0:
        print("even")
    else:
        print("odd")
evenodd(7)
evenodd(4


#default arguments
def myfun(x,y=50):
    print("x:",x)
    print("y:",y)
myfun(2,4)
myfun(3)


def sum(a,b):
    total=a+b
    return total
x=10
y=20
print(sum(2,3))
print("the sum of",x,"and",y,"is:",sum(x,y))


def add():
    x=30
    y=45
    z=x+y
    print("add=",z)
add()



#gloabal variable
x=5
y=8
def add():
    print("inside function sum=",x+y)
def demo():
    print("sub:",x-y)
add()
demo()
print("outside function sum=",x+y)



#creating global variable
x=40
def add():
    x=20
    print("inside function x=",x)
add()
print("outside function x=",x)


#global keyword
x=50
def add():
    global x
    x=20
    print("inside function x=",x)
add()
print("outside function x=",x)


x=3
def func(a):
    global x
    x=5
    return x*a
print(func(5))
print(x)


def add():
    a=int(input("enter the number 1:"))
    b=int(input("enter the number 2:"))
    print("add=",a+b)
def sub():
    a=int(input("enter the number 1:"))
    b=int(input("enter the number 2:"))
    print("sub=",a-b)
add()
sub()
'''