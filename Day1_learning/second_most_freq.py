#Next challenge: Find the second most largest number

from frequency_each_number import count_frequency,max_freq

def second_most_freq(numbers):
    

    largest=numbers[0]
    second_largest=numbers[0]
    for number in numbers:
        if number>largest:
            second_largest=largest
            largest=number
        elif number<largest and number > second_largest:
            second_largest=number

    
    freq_dict = count_frequency(numbers)
    c=freq_dict[second_largest]


    return {
        "second_largest_ number":second_largest,
        "Frequency":c
        
    }



#result=second_most_freq(numbers)

#Next challenge: Let's build on your frequency dictionary. Find all numbers that appear exactly twice.
# Next challenge: Let's build on your frequency dictionary. Find all numbers that appear exactly twice.



def freq_exactly_twice(numbers):
    freq_dict=count_frequency(numbers)
    print("Freq_DICT\n",freq_dict)
    dictt=[]
    for key,freq in freq_dict.items():
        if freq==2:
            dictt.append(key)


    return dictt


#res=freq_exactly_twice(numbers)

#print(res)

def freq_num_more_than_twice(numbers):
    freq_dict=count_frequency(numbers)
    dictt={}

    for key,freq in freq_dict.items():
        if freq%2 ==1:
            dictt[key] = freq

    return dictt
#numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30, 60, 60, 60, 60]
#res_more_than_twice=freq_num_more_than_twice(numbers)
#print(res_more_than_twice)

def freq_num_with_odd_freq(numbers):
    freq_dict=count_frequency(numbers)
    dictt={}

    for key,freq in freq_dict.items():
        if freq%2 ==1:
            dictt[key] = freq

    return dictt
#numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30, 60, 60, 60, 60]
#res_with_odd_freq=freq_num_with_odd_freq(numbers)
#print(res_with_odd_freq)


#Finding the first non repeating nu,ber

#numbers = [10, 20, 10, 30, 20, 50,40, 30]

def first_non_repeating_number(numbers):
    freq_dict=count_frequency(numbers)
    for number in numbers:
        if freq_dict[number]==1:
            return number
    return None
#print(first_non_repeating_number(numbers = [10, 20, 20, 10, 30,40]))


#first repeating number

def first_repeating_number(numbers):

    freq_dict=count_frequency(numbers)

    for number in numbers:
        if freq_dict[number] > 1:
            return number

    return None
print(first_repeating_number(numbers = [20,10, 20, 30, 20, 10, 40]))