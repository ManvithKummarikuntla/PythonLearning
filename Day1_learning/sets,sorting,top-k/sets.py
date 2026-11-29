a = [10, 20, 30, 10, 40]
b = [30, 40, 50, 60]

#find common

def find_common(a,b):
    set_a=set(a)
    set_b=set(b)

    common = set_a.intersection(set_b)
    unique=set_a.difference(set_b)
    union=set_a.union(set_b)


    return {
        "Common" : list(common),
        "Unique" :list(unique),
        "Union" :list(union)}

print(find_common(a,b))


numbers = [10, 20, 10, 30, 20, 40, 50, 30, 10]
def remove_duplicates(numbers):
    seen=set()
    result=[]
    for number in numbers:

        if number not in seen:
            seen.add(number)
            result.append(number)

    return result

print(remove_duplicates(numbers))


