def longest_consecutive_ones(number):
    if number == 0:
        return 0
    
    current_max = 0
    current_count = 0
    
    n = number

    while n > 0:
        if (n & 1) == 1:
            current_count += 1

            if current_count > current_max:
                current_max = current_count
        else:
            current_count = 0
        n = n >> 1

    print(f"Number: {number}")
    
    return current_max


num1 = 13
result1 = longest_consecutive_ones(num1)
print(f"Longest consecutive 1's for {num1} is: {result1}")

num2 = 123
result2 = longest_consecutive_ones(num2)
print(f"Longest consecutive 1's for {num2} is: {result2}")

num3 = 42
result3 = longest_consecutive_ones(num3)
print(f"Longest consecutive 1s for {num3} is: {result3}")