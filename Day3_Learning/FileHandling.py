"""
Write a Python program that:
1. Opens the file.
2. Reads all lines using readlines().
3. Removes newline characters using .strip().
4. Stores the names in a new list.
5. Prints the list.
"""

with open("C:/Users/my pc/Desktop/Python_learning/Day3_Learning/student.txt","r") as file:
    content = file.readlines()
    names=[]

    for line in content:
        names.append(line.strip())

    print(names)


def count_names(filename):

    with open(filename,"r") as file:

        content=file.readlines()

    return len(content)

result = count_names("C:/Users/my pc/Desktop/Python_learning/Day3_Learning/student.txt")
print(f"Total students: {result}")

def count_students(filename):
    with open(filename,"r") as file:
        result=[]
        for line in file:
            if line.strip():
                result.append(line)

    return len(result)
location="C:/Users/my pc/Desktop/Python_learning/Day3_Learning/student.txt"
print(count_students(location))
