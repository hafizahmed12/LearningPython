#function with multiple arguments
def maxFinder(*numbers):
    max_num = numbers[0]
    for x in numbers:
        if x > max_num:
            max_num = x
    return max_num
print(maxFinder(1,10,20,30,100,500,15045))