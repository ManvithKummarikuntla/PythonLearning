# #Find two numbers that add up to a target

# def two_numbers_add_target(numbers,target):

  

#     number=[]
#     for i in range(len(numbers)):
#         left=numbers[i]
#         right=numbers[len(numbers)-1-i]
#         current_current_sum=left+right
#         if current_current_sum==target:
#             number.append((left,right))

#     return number

# print(two_numbers_add_target(numbers,target))




def two_numbers_add_target(numbers, target):
    numbers=sorted(numbers)
    left = 0
    right = len(numbers)-1
    results=[]
    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == target:
            results.append([numbers[left], numbers[right]])
            left += 1
            right -= 1

        elif current_sum < target:
            left += 1
            
        else:
            right -= 1
            
      


    return results

numbers = [2, 4, 6, 8, 10, 12]
target = 18
print(two_numbers_add_target(numbers, target))

