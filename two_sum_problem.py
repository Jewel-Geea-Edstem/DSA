nums = [5, 9, 1, 2, 4, 15, 6, 3]
target = 13

# output =>  [1,4] ie indexes


# def two_sum(nums: list, target):
#     for i in range(0, len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] + nums[j] == target:
#                 return [i, j]


def two_sum(nums: list, target):
    dict1 = {}
    for i in range(0, len(nums)):
        remaining = target - nums[i]
        if remaining in dict1:
            return [dict1[remaining], i]
        dict1[nums[i]] = i


print(two_sum(nums, target))
