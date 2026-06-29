'''
#create file
f=open("pallavi.txt","x")


#write
a=open("pallavi.txt","w")
a.write("Disha computer institute\n""Rajarampuri\n" "Kolhapur\t""Jaysingpur")
a.close()


#open
f=open("pallavi.txt","r")
print(f.read())
f.close()


f=open("pallavi.txt","a")
f.write("\nnow the file has more content!")
f.close()


#open and read the file after the appending
f=open("pallavi.txt","rt")
print(f.read())


#del file
import os
os.remove("pallavi.txt")
'''

