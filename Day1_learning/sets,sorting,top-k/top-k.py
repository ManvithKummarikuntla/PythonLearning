from sorting import count_freq,sort_freq


"""Problem: Find the top 2 most frequent numbers.
"""
numbers = [10, 10, 20, 20, 30]
k = 0
def top_k_sorting(numbers,k):
    sort_dict=sort_freq(numbers)
    print(sort_dict)
    if k <= 0 :
        return []
    elif k>len(sort_dict):
        res=[]
        for number,frequency in sort_dict:
            res.append(number)
        return res
        
    else:
        cutoff_freq=sort_dict[k-1][1]

        result=[]
        for number,frequency in sort_dict:
            if frequency>=cutoff_freq:
                result.append(number)

    return result
    
print(top_k_sorting(numbers,k))



