#Find the most frequent character

text = "aabb ccd"

def find_char_freq(text):
    text=text.lower()
    char_dict={}
    for i in text:
        if i==" ":
            continue
        if i in char_dict:
            char_dict[i] +=1
        else:
            char_dict[i]=1

    return char_dict

print(find_char_freq(text))

def most_freq_char(text):
    text=text.lower()
    char_freq_dict=find_char_freq(text)

    max_freq=0
    for char,freq in char_freq_dict.items():

        if freq > max_freq:
            max_freq=freq
    same_freq_numbers=[]
    for char,freq in char_freq_dict.items():
        if freq == max_freq:
            same_freq_numbers.append((char,freq))

    return same_freq_numbers

print(most_freq_char(text))

    