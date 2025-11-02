from math import sqrt


n = 99999999998
number = n
result = []
for items in range(1, int(sqrt(number) + 1)):
    if number % items == 0:
        result.append(number // items)
        if number // items != items:
            result.append(items)
result.sort()
print(result)
