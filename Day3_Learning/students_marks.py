
    
def average_calculator(filename):


    try:   
        with open(filename,"r") as file:
            content = file.readlines() 
            scores=[]

            for line in content:
                student_data=line.strip().split(",")
                scores.append(int(student_data[1]))

            if not scores:
                raise ValueError("Enter Marks!!")

            for score in scores:
                if (score<0) or (score>100):
                    raise ValueError("Enter correct marks from (0-100).")
                
    except FileNotFoundError:
        raise FileNotFoundError("File Not Found!!")


    except ValueError as error:
        print(f"Error : {error}")
        return None
      
    else:
        average=sum(scores)/len(scores)
        return average

    finally:
        print("Program Run sucessfully!!")





filename="C:/Users/my pc/Desktop/Python_learning/Day3_Learning/students_marks.txt"

result = average_calculator(filename)

if result is not None:
    print(f"Average : {result}")


  


