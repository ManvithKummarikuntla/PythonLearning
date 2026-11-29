
numbers = [10, 20, 10, 30, 20, 10, 40, 30, 30, 30]

def count_freq(numbers):

    count={}
    
    for number in numbers:
        if number in count:
            count[number] +=1
        else:
            count[number]=1

    return count

#print(count_freq(numbers))

def sort_freq(numbers):
    count_dict=count_freq(numbers)

    return sorted(count_dict.items(),key=lambda x:x[1],reverse=True)


#print(sort_freq(numbers))