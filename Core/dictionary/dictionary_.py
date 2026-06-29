'''
thisdict={"brand":"ford",
          "model":"mustang",
          "year":1964}
print(thisdict)

thisdict={"brand":"ford",
          "model":"mustang",
          "year":1964}
print(thisdict["brand"])
print(thisdict["model"])
print(thisdict["year"])


thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964}
print(thisdict["brand"])


#duplicate not allowed
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964,
          "year":2020
          }
print(len(thisdict))
print(thisdict)


thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
print(type(thisdict))

thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
x=thisdict["model"]
print(x)

#get keys
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
x=thisdict.keys()
print(x)


car={"brand":"fort",
          "model":"mustang",
          "year":1964
     }
x=car.keys()
print(x)            #before the changes
car["color"]="white"
print(x)               #after the change
print(car)


thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
x=thisdict.keys()
print(x)
x=thisdict.values()
print(x)

car={"brand":"fort",
          "model":"mustang",
          "year":1964
     }
x=car.values()
print(x)                #befors the change
car["year"]=2020
print(x)                #after the chnage


#check if key exists
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
if "brand"in thisdict:
    print("yes,'brand'is one of the keys in the  thisdict dictionary")
else:
    print("no,there is no prize")
    print("brand"not in thisdict)


#change dict items
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
thisdict["year"]=2018
print(thisdict)


#update dict
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
thisdict.update({"color":"red"})
print(thisdict)


#remove dict item
#pop method
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
thisdict.pop("model")
print(thisdict)


#popitem method
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
thisdict.popitem()
print(thisdict)


#the del keyword
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
del thisdict["model"]
print(thisdict)


#the clear method
thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
thisdict.clear()
print(thisdict)
'''

thisdict={"brand":"fort",
          "model":"mustang",
          "year":1964
          }
del thisdict
print (thisdict)