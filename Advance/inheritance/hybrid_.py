'''
class base:
    def get(self):
        print("this is base1")
class base2(base):
    def get1(self):
        print("this is base2")
class base3(base2):
    def get2(self):
        print("this is derieved class")
b=base3()
b.get()
b.get1()
b.get2()


class student:
    def get_info(self):
        self.name=input("enter name=")
        self.roll=int(input("enter roll="))
class marks(student):
    def get_mrk(self):
        self.m1=(input("enter m1"))
        self.m2=(input("enter m1"))
        self.m3=(input("enter m1"))
        self.m4=(input("enter m1"))
        self.m5=(input("enter m1"))
class result(marks):
    def calc(self):
        self.total=self.m1+self.m2+self.m3+self.m4+self.m4+self.m5
        self.avg=self.total/5.0
    def disp(self):
        print('***STUDENT RECORD***')
        print('name=',self.name)
        print('roll=',self.roll)
        print('total=',self.total)
        print('percentage=',self.avg)
r=result()
r.get_info()
r.get_mrk()
r.calc()
r.disp()
'''