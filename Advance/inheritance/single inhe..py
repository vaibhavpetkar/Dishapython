'''
class base:
    def get(self):
        print("this is base class")
class derived(base):
    def get2(self):
        print("this is derived class")
d=derived()
d.get()
d.get2()


class student:
    def get(self):
        self.name=(input("enter roll number="))
        class marks(student):
            def get_mrk(self):
                self.m1=int(input("enter M1="))
                self.m2 = int(input("enter M2="))
                self.m3 = int(input("enter M3="))
                self.m4 = int(input("enter M4="))
            def calc(self):
                self.toatl=self.m1+self.m2+self.m3+self.m4
                self.avg=self.total/4.0
            def disp(self):
                print('name=',self.name)
                print('roll=',self.roll)
                print('total=',self.total)
                print('percentage=',self.avg)
    res=marks()
    res.get()
    res.get_mrk()
    res.calc()
    res.disp()
    '''