s = "abcddddav dd"
q = ["d", "a", "y", "u"]

dict1 = {}

for items in q:
    dict1[items] = dict1.get(items, 0)

for items in s:
    if items in dict1:
        dict1[items] += 1


print(dict1)
