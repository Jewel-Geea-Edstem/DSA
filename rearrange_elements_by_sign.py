nums = [3, 1, -2, -5, 2, -4]
# positve = [5,10,6]
# negative = [-3,-1,-10]

# output = [5,-3,10,-1,6,-10]


# def rearrange(nums: list):
#     postive_nums, negative_nums, i = [], [], 0
#     for items in nums:
#         if items >= 0:
#             postive_nums.append(items)
#         else:
#             negative_nums.append(items)
#     new_list = []
#     n, m = len(postive_nums), len(negative_nums)
#     while i < n + m:
#         if i < n:
#             new_list.append(postive_nums[i])
#         if i < m:
#             new_list.append(negative_nums[i])
#         i += 1
#     return new_list


def rearrange(nums: list):
    result = [0] * len(nums)
    positive_index, negative_index = 0, 1
    for i in range(0, len(nums)):
        if nums[i] >= 0:
            result[positive_index] = nums[i]
            positive_index += 2
        else:
            result[negative_index] = nums[i]
            negative_index += 2

    return result


print(rearrange(nums))
