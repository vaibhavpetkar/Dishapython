'''
thisset={"apple","banana","cherry","apple"}
print(thisset)

thisset={"apple","banana","cheery"}
print(len(thisset))


myset={"apple","banana","cherry"}
print(type(myset))


#loop
thisset={"apple","banana","cheery"}
for x in thisset:
    print(x)

thisset={"apple","banana","cherry"}
print("banana"not in thisset)


thisset={"apple","banana","cherry"}
tropical={"pineapple","mango","papaya","apple"}
thisset.update(tropical)
print(thisset)


#add elements
thisset={"apple","banana","cherry"}
thisset.add("orange")
print(thisset)


#remove item
thisset={"apple","banana","cherry"}
thisset.remove("banana")
print(thisset)


#remove banana using discard method
thisset={"apple","banana","cherry"}
thisset.discard("banana")
print(thisset)


thisset={"apple","banana","cherry",1,2,3}
for x in thisset:
    print(x)


thisset={"apple","banana","cherry"}
print("banana"not in thisset)


thisset={"apple","banana","cherry",2,3,4}
thisset.pop()            #last element delete
print(thisset)
'''