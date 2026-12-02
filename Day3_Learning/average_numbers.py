
def average_numbers(filename):

    try:
        with open(filename,"r") as file:
            next(file)
            number=[]
            for row in file:
                columns = row.strip().split(",")
                number.append(int(columns[2]))

            if not number:
                raise ValueError("No Numbers Found!!")

            elif any(x < 0 for x in number):
                raise ValueError("Negative Value Found!!" )
            
            
    except ValueError as error:
        print(f"Error : {error}")
        return None
    else:
        average=sum(number)/len(number)
        return average
    finally:
        print("```````````````````Compiled Sucessfully`````````````````")

filename="C:/Users/my pc/Desktop/Python_learning/Day3_Learning/numbers.csv"
result = average_numbers(filename)

if result is not None:
    print(result)