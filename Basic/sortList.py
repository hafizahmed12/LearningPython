def checkFar(n):
    return abs(n - 50) #the function absolute return only absolute mean onlu positive value
numberList = [1,2,100,500,51,52,53,84,78,65,45]
numberList.sort(key = checkFar)
print(numberList)