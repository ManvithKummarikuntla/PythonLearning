data = ["AI", "ML", "AI", "NLP", "ML", "AI", "Python", "NLP"]

counts = {}

for item in data:
    if item in counts:
        counts[item] += 1
    else:
        counts[item]=1

print(counts)

# Remove duplicates without loosing order
numbers = [10, 20, 10, 30, 20, 40, 10, 50]
new=[]

for number in numbers:
    if number not in new:
        new.append(number)
print(new)


"""
def second_largest(numbers):    pass

Requirements:
- Find the second-largest unique number.
- Don't sort the list.
- Don't use max() to directly find the answer.
- Handle duplicates.
- Handle a list that doesn't contain at least two unique values.
"""


numbers = [12, 5, 8, 21, 7, 14, 3]

#calculate the wsum of even numbers:

sum= 0
for number in numbers:
    if number%2==0:
        sum=sum+number

print(sum)

#HOw many even numbers

count=0
for number in numbers:
    if number%2==0:
        count+=1

print(count)

#create a new list with even

even_list=[]
for number in numbers:
    if number%2==0:
        even_list.append(number)


print(even_list)


#create a function called count_even(numbers)

def count_even(numbers):
    count=0
    for number in numbers:
        if number%2 == 0:
            count+=1

    return count


result=count_even([10, 15, 20, 25, 30])

print(result)


numbers = [10, 15, 20, 25, 30, 35, 40]
"""It should return a dictionary containing:
1. Total number of elements.
2. Number of even elements.
3. Number of odd elements.
4. Sum of all elements.
5. A list of even numbers."""

def analyze_numbers(numbers):
    count=0
    even=0
    even_list=[]
    odd=0
    total=0
    largest = numbers[0]
    second_largest=numbers[0]
    smallest=numbers[0]
    positive_list=[]
    negative_list=[]
    zero_list=[]
    for number in numbers:
        total=total+number
        count=count+1
        if number<smallest:
            smallest= number
            
        if number>largest:
            second_largest=largest
            largest=number
        elif number>second_largest and number>largest:
            second_largest=number

        if number%2==0:
            even=even+1
            even_list.append(number)

        else:
            odd=odd+1

        if number>0:
            positive_list.append(number)
        elif number<0:
            negative_list.append(number)
        else:
            zero_list.append(number)

        
        

    avg=total/count
    zero_count=len(zero_list)

    return{
        "Count" : count,
        "even_count":even,
        "odd_count" : odd,
        "sum" : total,
        "even_list" : even_list,
        "Largest_number" : largest,
        "Second_largest" : second_largest,
        "Smallest_number" : smallest,
        "Average" : avg,
        "Positive_list":positive_list,
        "Negative_list":negative_list,
        "Zero_count":zero_count


    }
numbers = [10, -5, 0, 25, -30, 0, 40, -2]
print(analyze_numbers(numbers))


