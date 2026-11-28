numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30]

def count_frequency(numbers):
    print("RNG CURRENT FILE =====")
    count={}

    for number in numbers:

        if number in count:
            count[number] += 1

        else:
            count[number]=1

    return count

def max_freq(count):
    
    max_count = 0
    most_freq_numb = None
    for number,frequency in count.items():

        if frequency > max_count:
            max_count=frequency
            most_freq_numb=number

    return {
        "number" : most_freq_numb,
        "frequency" : max_count
    }

if __name__ == "__main__":
    freq_dict=count_frequency(numbers)
    result= max_freq(freq_dict)
    print(result)

