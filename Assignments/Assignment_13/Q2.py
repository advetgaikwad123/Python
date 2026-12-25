def area(Radius,PI = 3.14):
    Result = 0
    Result = PI * Radius * Radius
    return Result

def main():
    value1 = int(input("Enter radius:"))

    Area = area(value1)

    print("Area of circle is: ",Area)

if __name__ == "__main__":
    main()   