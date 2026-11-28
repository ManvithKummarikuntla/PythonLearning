#Duplicate number detector


"""
def find_duplicates(numbers):
    seen=[]
    duplicates=[]

    for number in numbers:
        if number not in seen:
            seen.append(number)

        else:
            if number not in duplicates:
                duplicates.append(number)

    return {
        "Duplicates : " : duplicates,
        "Seen : " : seen
    }

print(find_duplicates(numbers))

"""
numbers = [10, 20, 10, 30, 20, 40, 10, 50, 30]
def find_duplicates(numbers):
    duplicates=[]
    

    for i in range(len(numbers)):
        already_added=False
        for j in range(i+1,len(numbers)):
            if numbers[i]==numbers[j]:
                already_added=True
        if already_added:
            if numbers[i] not in duplicates:
                duplicates.append(numbers[i])

    return {
        "duplicates : ": duplicates
    }

print(find_duplicates(numbers))
            
