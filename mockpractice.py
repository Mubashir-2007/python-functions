def even_odd(num):
    """To check if the number is even or odd"""

    if num%2==0:                 #If the number has zero remainder when divided by 2 it is even
        return "Even"
    else:
        return "Odd"
    
def positive_negative(num):
    """To check if the number is positive or negative"""

    if num>0:                     #If the number is greater than zero it is positive
        return "Positive"
    else:
        return "Negative"
    
def square_num(num):
    """To find the square of the number inputed"""

    return num**2                 #Exponential sign **

def cube_num(num):
    """To find the cube of the number inputed"""

    return num**3                  #Exponential sign **

def main():
    """MAIN FUNCTION"""
    
    num=int(input("Enter a number:"))
    result1=even_odd(num)
    result2=positive_negative(num)
    result3=square_num(num)
    result4=cube_num(num)

    print("The number is:",result1)
    print("The number is:",result2)
    print("The square of the number is:",result3)
    print("The cube of the number is:",result4)

main()
