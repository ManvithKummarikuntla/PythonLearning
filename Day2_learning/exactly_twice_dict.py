## Find numbers that appear exactly twice

numbers = [10, 20, 10, 30, 20, 10, 40, 50, 40, 40]

def find_exactly_twice_ids(numbers):
    repeated_num={}

    for number in numbers:
        if number in repeated_num:
            repeated_num[number]+=1

        else:
            repeated_num[number] = 1

    repeated_twice=[]
    for number,freq in repeated_num.items():
        if freq==2:
            repeated_twice.append(number)

    return repeated_twice

    

print(find_exactly_twice_ids(numbers))