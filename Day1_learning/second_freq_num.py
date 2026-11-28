from frequency_each_number import count_frequency

def second_most_freq(numbers):
    print("===== RUNNING CURRENT FILE =====")
    count_dict=count_frequency(numbers)
    #second_max_freq
    largest_freq=0
    second_largest_freq=0
    second_largest_number=None
    for c,frequency in count_dict.items():

        if frequency>largest_freq:
            second_largest_freq=largest_freq
            largest_freq=frequency
            second_largest_number=c
        elif frequency<largest_freq and frequency>second_largest_freq:
            second_largest_freq=frequency
            second_largest_number=c

    return{
        "number": second_largest_number,
        "frequency": second_largest_freq
    }
numbers = [10, 20, 10, 20, 30, 30]

print(second_most_freq(numbers))

