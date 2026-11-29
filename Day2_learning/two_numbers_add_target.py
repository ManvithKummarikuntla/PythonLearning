#Find two numbers that add up to a target

numbers = [2, 4, 6, 8, 10, 12]
target = 14

def two_numbers_add_target(numbers,target):

    left=numbers[0]
    right=len(numbers)-1

    if left+right==target:
        return left,right

    left+=1
    right-=1

print(two_numbers_add_target(numbers,target))

    
