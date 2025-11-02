n = 1661
# https://youtu.be/ecZVpAZ37UI
original_value = n
result = 0
while original_value > 0:
    # taking the modulus first which yields 1234%10->4
    ld = original_value % 10
    result = (result * 10) + ld

    original_value //= 10
if result == n:
    print(True)
else:
    print(False)

# time complexity is O(log10(n))
