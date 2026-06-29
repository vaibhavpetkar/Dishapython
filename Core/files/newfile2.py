'''
f=open("sam.txt","x")


f=open("sam.txt")
print(f.read())


f=open("sam.txt","rt")
print(f.read())


f=open("sam.txt","r")
print(f.read(45))



f=open("sam.txt","r")
print(f.readline())
print(f.readline())
print(f.readline())


f=open("sam.txt","r")
for x in f:
    print(x)


f=open("sam.txt","r")
print(f.readline)
print(f.readline)
f.close()


p=open("sam.txt","w")
p.write("hello good morning evrybody\n""hello world")
p.close()


f=open("sam.txt","r")
print(f.read())
f.close()


f=open("sam.txt","a")
f.write("\nnow the file has more content!")
f.close()


f=open("sam.txt","r")
print(f.read())
'''

