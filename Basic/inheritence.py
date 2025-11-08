class person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
p1 = person("muhammad", "ahmad")
class student(person):
   def __init__(self,fname, lname, id):
       super().__init__( fname, lname)
       self.id = id
   def printData(self):
       print(self.fname, self.lname, self.id)
stuen1 = student("ahmad", "azhar", 30)
stuen1.printData()
