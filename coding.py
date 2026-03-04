
values = input().strip().split()
L = int(values[0])
R = int(values[1])

found = False   # To check if at least one number exists

for num in range(L, R + 1):

    if num % 7 != 0:
        continue

    if num % 5 == 0:
        continue

    # Condition : Not a palindrome
    temp = num
    reverse = 0
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10

    if reverse == num:
        continue

    # Condition : No repeated digits
    temp = num
    digits = []
    repeat = False

    while temp > 0:
        digit = temp % 10
        if digit in digits:
            repeat = True
            break
        digits.append(digit)
        temp //= 10

    if repeat:
        continue

    print(num, end=" ")
    found = True

if not found:
    print(-1)