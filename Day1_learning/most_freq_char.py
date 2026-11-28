from fiirst_unique_character import unique_char


text="swiss"

def most_freq_char(text):
    char_dict=unique_char(text)

    max_freq=0
    most_freqchar=text[0]

    for char,freq in char_dict.items():
        if freq>max_freq:
            max_freq=freq
            most_freqchar=char

    return {
        "Most Freq Char ": most_freqchar,
        "Max_freq" : max_freq
    }

print(most_freq_char(text = "programming"))