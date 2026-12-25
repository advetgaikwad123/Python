No = int(input("Enter a number: "))

sum = 0
i = 1

while i < No:
    if No % i == 0:
        sum = sum + i
    i = i + 1

if sum == No:
    print("Perfect Number")
else:
    print("Not a Perfect Number")