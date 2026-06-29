
#a function is a block of code which only runs when its called
'''
def hi():
    print("hello from a function")
hi()
hi()
hi()


def name():
    print("samruddhi")
name()
name()
name()


#my function

def my_function():
    print("disha")
    print("hello from a function")
    print("hello")
my_function()
my_function


#arguments

def my_function(x):
    print(x + "is my name")
my_function("Rahul")
my_function("Meera")


#no. of arguments
def my_function(fname,lname):
    print(lname+" "+fname)
my_function("raj","rohan")


#aribitary arguments
def my_function(*kids):
    print("The youngest child is",kids)
    print("The youngest child is"+str(kids))
my_function("Email","Tobias","linus")


def hi(*foods):
    hi("maggi","pizza","sweet")
        print("my favourite:"+foods[1])

def fruits(*fruitlist):
    print("i like:",fruitlist[1])
    print("i like:", fruitlist[0])
    print("i like:", fruitlist[2])
fruits("mango","banana","apple")


#keyword arguments
def my_function(child3,child2,child1):
    print("the youngest child is"+child2)
    my_function(child1="pratulya",child2="rahul",child3="raj")
    my_function(child3,child2,child1)


def my_function(country="India"):
    print("i am from"+country)
    my_function("Sweden")
    my_function("USA")
    my_function()
    my_function()


def my_function(flower):
    for x in flower:
        print(x)
        fruits=["apple","banana","cherry"]
        flower={"rose","mogra","chafa"}
        my_function(flower)


#return values
def my_function(x):
    return 5*x
print("value=",my_function(3))
print(my_function(5))
print(my_function(9))


def myfun():
    x="hello world!"
    y="c programming"
    print(x,y)
myfun()
myfun()


def add_nums(num1,num2):
    sum=num1+num2
    print(sum)
add_nums(10,20)


def fun(*n):
        return n
print(fun("disha",45,'a'))


#no argu no return
def add():
    a=int(input("enter A="))
    b=int(input("enter B="))
    c=a+b
    print("addition=",c)
add()
add()


#with argu no return
def add():
    a=int(input("enter A="))
    b=int(input("enter B="))
    c=a+b
    print("addition=",c)
add(10,20)
add(54,67)


#no argu with return
def add():
    def add():
        a = int(input("enter A="))
        b = int(input("enter B="))
        c = a + b
        return c
print("addition=",add())
print("addition=",add())

#wirh argu with return
def add(a,b):
    c=a+b
    return c
print("addition=",add(10,20))
print("additon=",add(56,76))
'''