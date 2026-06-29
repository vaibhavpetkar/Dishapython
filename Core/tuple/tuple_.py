'''
#create a tuple
thistuple=("apple","banana","cherry","apple")
print(thistuple)

tuple1=("apple","banana","cherry")
tuple2=(1,4,5,7)
tuple3=(True,False,True)
print(tuple1)
print(type(tuple1))
print(len(tuple1))


thistuple=("apple","banana","cherry")
print(thistuple[-1])


thistuple=("apple","banana","cherry","orange","kiwi","mango","melon")
print(thistuple[4:7])


thistuple=("apple","banana","cherry","orange","kiwi","mango","melon")
print(thistuple[:2])


thistuple=("apple","banana","cherry","orange","kiwi","mango","melon")
print(thistuple[2:])


#cannot change the elements stored as compared to list
l1=[1,2,3,4,5,6,7]
t1=(1,2,3,4,5,6,7)
#l1[4]=1
t1[4]=1                  #error occured
print(l1)
print(t1)


#update tuple
fruit_tuple=("apple","orange","mango")
print("tuple before updation:",fruit_tuple)
fruit_list=list(fruit_tuple)
fruit_list[1]="banana"
fruit_tuple=tuple(fruit_list)
print("Tuple after updation:",fruit_tuple)


x=("apple","banana","cherry")
y=list(x)
y[1]="kiwi"
x=tuple(y)
print(x)


#add items
thistuple=("apple","banana","cherry")
y=list(thistuple)
y.append("orange")
thistuple=tuple(y)
print(thistuple)


thistuple=("apple","banana","cherry")
y=list(thistuple)
y.remove("apple")
thistuple=tuple(y)
print(thistuple)


thistuple=("apple","banana","cherry")
print(thistuple)
del thistuple


 #unpack tuples
 fruits=("apple","banana","cherry")
(green,yellow,red)=fruits
print(green)
print(yellow)
print(red)


fruits=("apple","banana","cherry","strawberry","rasberry")
(green,yellow,*red)=fruits
print(green)
print(yellow)
print(red)


fruits=("apple","mango","papaya","pineapple","cherry")
(green,*tropic,red)=fruits
print(green)
print(tropic)
print(red)


#join tuple
tuple1=(5,6,7,8)
tuple2=(1,2,3)
tuple3=tuple1+tuple2
print(tuple3)


#multiply the fruits
fruits=("apple","banana","cherry")
mytuple=fruits*5
print(mytuple)
'''

