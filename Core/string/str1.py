'''
print("hello")
print('hello')

a="hello"
print(a)







#multiple Line string
a="""lorem ipsum doldo sit,amet,consectetur adiipising elitsed do eiudderf sdjdkfjd
   kekej udndj ayahas kdk"""

print(a)

'''
#adding white space
print("disha\ncomputer\npython")

print("disha\tcomputer\npython")
'''
Multi line comments
#string are arrays
a="Hello,World!"
print(a[5])


#looping through a string
for x in "banana":
    print(x)

'''






'''
txt="the best things in life are free!"
print("the" in txt)



txt="the best things in life are free!"
if"tree"in txt:
    print("yes,'free'is present.")
else:
    print("no")




#check if NOT
txt="the best things in life are free!"
print("bestt"not in txt)


txt="the best things in life are free!"
if"bestt"not in txt:
    print("no,'expensive'is NOT present")
else:
    print("it present")


#slicing string
b="hello,world!"
print(b[1:4])


b="hello,world!"
print(b[:5])



b="hello world!"
print(b[2:])

b="hello world!"
print(b[6:-2])


#the upper method
a="hello,world!"
print(a.upper())


#lower method
a="HELLO WORLD!"
print(a.lower())


#remove white space
a="   hello,world   "
print(a)
print(a.strip())#returns"hello,world!"


#the strip method
a="    hello,world!   "
print(a)
print(a.strip())#returns"hello,world!"


#the replace method
a="hello,WHrdld!"
print(a.replace("H","j"))


#split string
a="hello world!welcome"
print(a)
print(a.split(" "))


#sting concetation
a="hello"
b="world"
c=a+b
print(c)


a="hello"
b="world"
c=a+" "+b
print(c)

#string format
age=34
txt="my name is john,i am"+str(age)
print(txt)

#use the format()
a=20
print(f"value of{a}is int")

age=45
txt="my name is john and i am{}"
print(txt.format(age))

import string
print("all letters:   "+string.ascii_letters)-
print("lowercase:     "+string.ascii_lowercase)
print("uppercase:     "+string.ascii_uppercase)
print("punctuation    "+string.punctuation)
print("numbers:       "+string.digits)
print("hex digits:    "+string.hexdigits )
print("oct digits:    "+string.octdigits)
print("whitespace:    "+string.whitespace)
print("printable:     "+string.printable)
'''