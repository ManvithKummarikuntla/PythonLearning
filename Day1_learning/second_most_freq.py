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

numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30]

result=second_most_freq(numbers)

print(result)



