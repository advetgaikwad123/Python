def cube(No):
    Result = 0
    Result = No * No * No
    return Result

def main():
    value1 = int(input("Enter a number : "))

    Ans = cube(value1)

    print("Cube of the number is :",Ans)


if __name__ == "__main__":
    main()