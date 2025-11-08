class mycar:
    def __init__(self, nm, clr, mdl, mil):
        self.name = nm
        self.color = clr
        self.model = mdl
        self.milage = mil
    def __str__(self):
        return f"{self.name}, {self.color}, {self.model}, {self.milage}"
    
car1 = mycar('Toyota', "Blue", 2009, 21)
print(car1)
