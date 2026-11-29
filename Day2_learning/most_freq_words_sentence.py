#Most frequent words in a sentence
import string

text = "AI is growing fast. AI is changing technology. AI is useful."

def most_freq_words_sentence(text):
    for char in string.punctuation:
    
        text=text.replace(char,"")

    words=text.lower().split()
    

    words_count={}

    for word in words:
        if word in words_count:
            words_count[word] +=1
        else:
            words_count[word]=1
    
    max_freq=0
    for word,freq in words_count.items():
        if freq>max_freq:
            
            max_freq=freq
    same_freq_words=[]
    for word,freq in words_count.items():
        if freq== max_freq:
            same_freq_words.append((word,freq))

    return same_freq_words

print(most_freq_words_sentence(text))


