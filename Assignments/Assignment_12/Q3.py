from logic import Addition,Substraction,Multiplication,Divison

def main():
    value1 = int(input("Enter 1st number:"))
    value2 = int(input("Enter 2nd number:"))

    Ans = Addition(value1,value2)

    print("Addition is:",Ans)

    Ans = Substraction(value1,value2)

    print("Substraction is:",Ans)

    Ans = Multiplication(value1,value2)

    print("Multiplication is:",Ans)

    Ans = Divison(value1,value2)

    print("Divison is:",Ans)




if __name__ == "__main__":
    main()