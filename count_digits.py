# n = 43219
# original_value = n
# count = 0
# while original_value > 0:
#     count += 1
#     original_value //= 10
# print(f"the original value {n}, counted  value is {count} ")

from math import log10

n = 43219
original_value = n
print(f"the number's {n} , number of digits is {int(log10(original_value) + 1)}")


# Both methods work just fine :)
# Time complexity is O(log10(n))
# since it's being divided by 10
