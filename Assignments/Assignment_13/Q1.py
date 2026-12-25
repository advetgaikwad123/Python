def area(leng,width):
    Result = 0
    Result = leng * width
    return Result

def main():
    value1 = int(input("Enter length:"))
    value2 = int(input("Enter Width:")) 

    Area = area(value1,value2)

    print("Area rectangle is: ",Area)

if __name__ == "__main__":
    main()    
