n = 1234
original_value = n
count = 0
while original_value > 0:
    remainder = original_value % 10
    print(remainder)
    original_value //= 10
