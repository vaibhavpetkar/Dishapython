'''
#creating class
class student:
    name="rocky"
    roll=5
s1=student()
print(s1.name)
print(s1.roll)


class myclass:
    x=5
s=myclass()
print(myclass.x)


#create object of a class
obj_name=class_name()
s1=student()


#creating class
    s1=student()
    print("name:",s1.name)
    print("roll:".s1.roll)


class emp:
    id=5
    name="abc"
    def emp_fun(self):
        print("hello world")
        print("emp id is:",self.id)
        print("emp name is:",self.name)
obj=emp()
obj.emp_fun()


class student:
    rollno=5
    name="abc"
    def fun1(self,a,b):
        print(self.rollno)
        print(self.name)
        print(a+b)
obj=student()
obj.fun1(45,67)


class emp:
    name="paresh"
    id=2
    def empfun(self):
        print("welcome to classes and obj")
        print(self.name)
        print(self.id)
obj=emp()
obj.empfun()


class myclass:
    x=5
obj=myclass()
print(obj.x)


class person:
    firstname="siya"
    lastname="jiya"
    age=67
    print("hello")
obj=person()
print(obj.firstname)
print(obj.lastname)
print(obj.age)


class emp:
    id=6
    salary=4552
    def fun(self):
        print("Welcome")
        print(self.salary)
        print(self.id)
obj=emp()
obj.fun()



class student:
    def get(self):
        self.roll=int(input("enter roll no"))
        self.name=input("enter name")
        self.marks=int(input("enter marks"))
    def disp(self):
        print("name:",self.name)
        print("roll:",self.roll)
        print("marks:",self.marks)
s1=student()
s1.get()
s1.disp()


class stud():
    roll=int(input("enter roll no"))
    name=input("enter name")
    def show(self):
        print("stud roll no is:",self.roll)
        print("stud name is:",self.name)
o=stud()
o.show()


class Student:
    roll_num=23
    name="john"
    def display(self):
        print("student roll no is:",self.roll_num,"\n","stud name is:",self.name)
st=Student()
st.display()


class stud():
    roll=int(input("enter roll no"))
    name=input("enter namme")
    print("stud roll no is:",roll)
    print("stud name is:",name)
o=stud(
    '''