def square(No):
    Result = 0
    Result = No * No
    return Result

def main():
    value1 = int(input("Enter a number : "))

    Ans = square(value1)

    print("Square of the number is : ",Ans)


if __name__ == "__main__":
    main()

