from math import log10

n = 153
original_value = n
length = int(log10(original_value) + 1)
sum = 0
while original_value > 0:
    extracted_value = original_value % 10
    original_value //= 10
    sum += extracted_value**length

print(sum == n)
