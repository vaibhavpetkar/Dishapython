'''
mylist=["apple","banana","cherry",5,6.7]
print(mylist)




#store multiple items
abc=["apple","banana","cherry","apple"]
print(abc[2])
print(abc)


#list items are orderd,changeble and allow duplicate values
#allow duplicates
thislist=["apple","banana","cherry","apple","cherry",5,5.6]
print(thislist)


#list length
thislist=["apple","banana","cherry"]
print(len(thislist))


thislist=["apple","banana","cherry"]
print(type(thislist))#list items-data types


#list items-data types
list1=["apple","banana","cherry"]
list2=[1,5,7,9,3]
list3=[True,False,False]
print(list1)
print(list2)
print(list3)


list1=["abc",34,True,40,"male"]
print(list1)
print(len(list1))
print(type(list1))

mylist=["apple","banana","cherry"]
print(type(mylist))


#access list items
thislist=["apple","banana","cherry"]
print(thislist[0])


#negative indexing
thislist=["apple","banana","cherry"]
print(thislist[-1])

#range od indexes
thislist=["apple","banana","cherry","orange","kiwi","melon","mango"]
print(thislist[2:5])

#the search will start at indexes 2 and end at index 5
thislist=["apple","banana","cherry","orange","kiwi","melon","mango"]
print(thislist[:4])

thislist=["apple","banana","cherry","orange","kiwi","melon","mango"]
print(thislist[4:])


#range od negative indexes
thislist=["apple","banana","cherry","orange","kiwi","melon","mango"]
print(thislist[-4:-1])



#check if items exists
thislist=["apple","banana","cherry"]
if"apple"in thislist:
    print("Yes,'apple'is in the fruits list")
else:
    print("no apple not in fruit list")
'''