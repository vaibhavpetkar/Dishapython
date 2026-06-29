'''class abc:

    def __init__(self):    #default constructor
        self.roll=int(input("Enter Roll="))
        self.name=input('Enter Name=')
    def disp(self):
        print('Name:',self.name)
        print('Roll=',self.roll)


a=abc()
a.disp()
'''

class Addition:

    def __init__(self,a,b):  #parameterized
        print('addition=',a+b)

a=Addition(10,20)