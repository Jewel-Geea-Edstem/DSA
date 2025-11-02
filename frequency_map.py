nums = [5, 6, 7, 7, 1, 9, 1, 1, 1, 5, 1, 1]

dict1 = {}

for items in range(0, len(nums)):
    dict1[nums[items]] = dict1.get(nums[items], 0) + 1

print(dict1)
