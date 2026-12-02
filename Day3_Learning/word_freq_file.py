"""
{
    "AI": 2,
    "is": 3,
    "growing": 1,
    "Python": 1,
    "useful": 2
}"""
import string
file_path="C:/Users/my pc/Desktop/Python_learning/Day3_Learning"
def word_frequency(filename):
    try:
        with open(filename,"r") as file:

            content = file.read().lower()
            print(content)
            translator = str.maketrans("","",string.punctuation)

            cleaned_word=content.translate(translator)
            print(cleaned_word)

            words=cleaned_word.split()
            words_dict={}

            for word in words:
                if word in words_dict:
                    words_dict[word] +=1
                else:
                    words_dict[word]=1

        return words_dict
    except (IsADirectoryError,PermissionError):
        print("Directory Not Found!!")
        print(f"Error: '{file_path}' is a folder, not a file.")
        return {}
    except FileNotFoundError:
        print("File Does Not Exist!!")
        return {}


print(word_frequency(file_path))    


