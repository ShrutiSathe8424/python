num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10          # get last digit
    reverse = reverse * 10 + digit  # build reversed number
    num //= 10                # remove last digit

print("Reversed number is:", reverse)
