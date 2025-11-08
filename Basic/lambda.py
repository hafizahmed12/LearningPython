#using lambda function with map(), filter(), and sorted()
#map
number = [1,2,3,4,5]
newNumber = list(map(lambda a: a ** 2, number))
print(newNumber)
#filter prints values base on true or false 
even = list(filter(lambda a : a % 2 == 0, number))
print(even)
#sort() function use to sort a dictionary based on there values passed as keys
myDictionary = {'M_Ahmad' : 19,
                'Tayyab' : 13,
                'Basit': 2100}
newDictionary = sorted(myDictionary, key=lambda a : a[1])
print(newDictionary)