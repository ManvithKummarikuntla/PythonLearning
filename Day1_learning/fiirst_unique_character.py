#First unique character in a string

text = "aabbcc"
def unique_char(text):
  
    char_dict={}
    for char in text:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

#print(unique_char(text))

def first_unique_char(text):

    char_dict=unique_char(text)

    for char in text:
        if char_dict[char]==1:
            return char
    return None
#print(first_unique_char(text))


