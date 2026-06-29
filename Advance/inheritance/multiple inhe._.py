'''
class base1:
    def get1(self):
        print("this is base class")
class base2:
    def get2(self):
        print("this is base2")
class derived(base1,base2):
    def get3(self):
        print("this is derived class")
d=derived()
d.get1()
d.get2()
d.get3()


class student:
    def get(self):
        print(input("enter name="))
        self.roll=int(input("enter roll="))
        self.m1=int(input("enter mark="))
        self.m2= int(input("enter mark="))
        self.m3= int(input("enter mark="))
        self.m4= int(input("enter mark="))
        self.m5= int(input("enter mark="))
class sport:
    def get_smrk(self):
        self.s1=int(input("enter sport mark="))
        self.s2= int(input("enter sport mark="))
        self.s3= int(input("enter sport mark="))
class result(student,sport):
    def calc(self):
        self.avg=(self.m1+self.m2+self.m3+self.m4+self.m5)/5.0
        self.avg1=(self.m1+self.m2+self.m3)/3.0
    def disp(self):
        print('name=',self.name)
        print('roll=',self.roll)
        print('average of marks=',self.avg)
        print('average of sport marks=',self.avg1)
res=result()
res.get()
res.get_smrk()
res.calc()
res.disp()
'''

