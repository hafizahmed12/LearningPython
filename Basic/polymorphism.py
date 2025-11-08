#trying polymorphism
class car:
    def __init__(self, name, year):
        self.name = name
        self.year = year
    def move(self):
        print("car Moving")

class truck:
    def __init__(self, name, year):
        self.name = name
        self.year = year
    def move(self):
        print("truck moving") 
class boat:
    def __init__(self, name, year):
        self.name = name
        self.year = year
    def move(self):
        print("boat syncing")

car1 = car("toyota", 2009)
boat1 = boat("samsung", 1998)
truck1 = truck("mercedez", 2004)

for x in (car1 , boat1, truck1):
    x.move()