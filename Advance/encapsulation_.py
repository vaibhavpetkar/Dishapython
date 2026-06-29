'''
class Public:
    def __init__(self):
        self.name="John"
    def display_name(self):
        print(self.name)
obj=Public()
obj.display_name()
print(obj.name)


class protected:
    def __init__(self):
        self._age=34
class subclass(protected):
    def display_age(self):
        print(self._age)
obj=subclass()
obj.display_age()


class private:
    def __init__(self):
        self.__salary=5000
    def salary(self):
        return self.__salary
obj=private()
print(obj.__salary())
'''