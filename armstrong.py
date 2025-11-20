num = int(input("Enter a number: "))

num_str = str(num)
n = len(num_str)  

total = 0
for digit in num_str:
    total += int(digit) ** n

if num == total:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
