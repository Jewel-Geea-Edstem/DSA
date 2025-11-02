nums = [4, 5, 0, 1, 6, 2]

n = len(nums)


def find_missing_numbers(nums):
    # i = 0
    # dict1 = {}
    # for i in range(0, n + 1):
    #     dict1[i] = 0
    # for items in nums:
    #     dict1[items] = 1
    # for k, v in dict1.items():
    #     if v == 0:
    #         return k
    sum = 0
    for items in nums:
        sum += items

    return n * (n + 1) / 2 - sum


print(find_missing_numbers(nums))
