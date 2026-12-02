number = int(input("Enter a number: "))

if number < 0:
    print("Not an Armstrong number")
else:
    original = number
    temp = number
    digit_count = 0

    if temp == 0:
        digit_count = 1
    else:
        while temp > 0:
            digit_count += 1
            temp //= 10

    temp = number
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** digit_count
        temp //= 10

    if total == original:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")
