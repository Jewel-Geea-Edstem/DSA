nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
nums2 = [-1, -1, -1, 4, -1, 6]


# def max_sub_array(nums):
#     n = len(nums)
#     total, maximumm = 0, float("-inf")
#     for i in range(0, n):
#         total = 0
#         for j in range(i, n):
#             total += nums[j]
#             if maximumm < total:
#                 maximumm = total
#     return maximumm


def max_sub_array(nums):
    total, maximum = 0, float("-inf")
    for i in range(0, len(nums)):
        total += nums[i]
        maximum = max(total, maximum)
        if total < 0:
            total = 0
    return maximum


print(max_sub_array(nums))
