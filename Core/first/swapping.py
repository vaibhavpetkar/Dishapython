#swapping\
'''
a=int(input('enter the value of a='))
b=int(input('enter the value of b='))
print('before swapping=')
print('a=',a,"\tb=",b)
a=a+b
b=a-b
a=a-b
print("after swapping=")
print('a=',a,"\tb=",b)'''
#swapping
a=int(input('enter the value of a='))
b=int(input('enter the value of b='))
print('before swapping=')
print('a=',a,"\tb=",b)
c=a
a=b
b=c
print("after swapping=")
print('a=',a,"\tb=",b)