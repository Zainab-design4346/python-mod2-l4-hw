def manual_binary_to_decimal(binary_str):
    decimal = 0
    for i, digit in enumerate(binary_str[::-1]):
        if digit == '1':
            decimal += 2**i
    return decimal
print(manual_binary_to_decimal("1101"))