n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
m = [10, 111, 1, 9, 5, 67, 2]

dict1 = {}
for items in range(0, len(m)):
    dict1[m[items]] = dict1.get(m[items], 0)

for items in range(0, len(n)):
    dict1[n[items]] = dict1.get(n[items], 0) + 1

print(dict1)
