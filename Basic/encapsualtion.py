#Using encapsulation for validating data 
#we will declare data as private members
class person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    def getAge(self):
        return self.__age
    def setAge(self, age):
        if age > 0:
            self.__age = age
        else: 
            print("Age must be greater then 00")
    
person1 = person("Muhammad", 19)
print(person1.getAge())
person1.setAge(0)