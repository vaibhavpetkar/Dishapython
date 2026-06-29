'''
#exception handling
b=2
try:
    print(b)
except:
    print("an exception occured")


#many exception
j=2
try:
    print(j)
except:
    print("variable is not defined")


#else
l=5
try:
    print(l)
except:
    print("something went wrong")
else:
    print("nothing went wrong")


try:
    a=10
    print("value of x:",a)
except:
    print("an exception occured")
else:
    print("this is else stamtment")


try:
    a=10
    b=0
    c=a/b
    print("value of c:",c)
except:
    print("don't put zero in denominator")
else:
    print("this is else statement")


#finally
o=2
try:
    print(o)
except:
    print("something went wrong")
finally:
    print("the'try except'is finished")


j=2
try:
    print(j)
except:
    print("something went wrong")
finally:
    print("the'try except'is finished")


try:
    a=10
    b=5
    c=a/b
    print("value of c:",c)
except:
    print("don't put zero  in denominator")
else:
    print("this is else statment")
finally:
    print("this is finally block")
    '''