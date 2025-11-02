nums = [1, 1, 1, 2, 3, 4, 4, 7, 9, 9, 9, 10]
nums2 = [1, 1, 2]


def remove_duplicates(nums: list):
    dict1 = {}
    for items in nums:
        dict1[items] = dict1.get(items, 0) + 1

    return len(dict1)


print(remove_duplicates(nums))
