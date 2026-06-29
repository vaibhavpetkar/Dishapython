'''
class base:
    def get(self):
        print("this is base class")
class derieved1(base):
    def get1(self):
        print("this is derieved class1")
class derieved2(base):
    def get2(self):
        print("this is derieved class2")
d1=derieved1()
d1.get()
d1.get1()

d2=derieved2()
d2.get()
d2.get2()
'''


class employee:
    def get(self):
        self.name=input("enter name=")
        self.id=(input("enter id="))
class worker(employee):
    def get_details(self):
        self.salary=int(input("enter salary="))
    def disp_details(self):
            print("*****manager record*****")
            print('name=',self.name)
            print('id=',self.id)
            print('salary=',self.salary)
class manager(employee):
    def get_info(self):
        self.allowance=int(input("enter allowance="))
    def disp(self):
        print("*****manager record*****")
        print('name=', self.name)
        print('id=', self.id)
        print('allowance=',self.allowance)
w=worker()
w.get()
w.get_details()

m=manager()
m.get()
m.get_info()

w.disp_details()
m.disp()