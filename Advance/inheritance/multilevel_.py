'''
class base1:
    def get1(self):
        print("this is grand parent class")
class base2(base1):
    def get2(self):
        print("this is base class")
class derieved(base2):
     def get3(self):
        print("this is derieved class")
d=derieved()
d.get1()
d.get2()
d.get3()


class student:
    def get(self):
        self.roll=int(input("enter roll="))
        self.name=(input("enter name="))
class marks(student):
    def get_mrk(self):
        self.m1=int(input('enter mark='))
        self.m2=int(input('enter mark='))
        self.m3=int(input('enter mark='))
        self.m4=int(input('enter mark='))
        self.m5=int(input('enter mark='))
class sport(marks):
    def get_smrk(self):
        self.s1=int(input("enter sport mark="))
        self.s2= int(input("enter sport mark="))
        self.s3= int(input("enter sport mark="))

    def calc(self):
        self.avg1= (self.m1 + self.m2 + self.m3 + self.m4 + self.m5) / 5.0
        self.avg = (self.m1 + self.m2 + self.m3) / 3.0
    def disp(self):
        print("****STUDENT RECORD****")
        print('name=',self.name)
        print('roll=',self.roll)
        print('average of marks=',self.avg)
        print('average of sports marks=',self.avg1)
a=sport()
a.get()
a.get_mrk()
a.get_smrk()
a.calc()
a.disp()
'''