'''
from abc import ABC ,abstractmethod

class vehicle(ABC):
    @abstractmethod
    def drive(self):
        pass

class car(vehicle):
    def drive(self):
        return"car is driving on the road"

class boat(vehicle):
    def drive(self):
        return"boat is sailing on the water"

my_car=car()
my_boat=boat()

print(my_car.drive())
print(my_boat.drive())


from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog(animal):
    def sound(self):
        return"bark"
class cat(animal):
    def sound(self):
        return"meow"
d=dog()
print(d.sound())

c=cat()
print(c.sound())


from abc import ABC,abstractmethod
class animal(ABC):
    @property

    @abstractmethod
    def species(self):
        pass
class dog(animal):
    @property
    def species(self):
        return"canine"
dog=dog()
print(dog.species)
'''