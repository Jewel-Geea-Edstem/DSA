nums = [1, 99, 101, 98, 2, 5, 3, 100, 1, 1]


# def longest(nums):
#     n, max_count = len(nums), 0
#     for i in range(0, n):
#         count = 1
#         num = nums[i]
#         while num + 1 in nums:
#             count += 1
#             num = num + 1
#         max_count = max(max_count, count)
#     return max_count


# def longest(nums: list):
#     if not nums:
#         return 0
#     longest, count = 1, 1
#     nums.sort()
#     for i in range(0, len(nums)):
#         if nums[i] == nums[i - 1]:
#             continue
#         elif nums[i] == nums[i - 1] + 1:
#             count += 1
#         else:
#             count = 1
#         longest = max(longest, count)
#     return longest


def longest_consecutive(nums):
    unique_set = set(nums)
    longest = 0
    for items in unique_set:
        if items - 1 not in unique_set:
            count = 1
            current_value = items
            while current_value + 1 in unique_set:
                count += 1
                current_value += 1
            longest = max(longest, count)
    return longest


print(longest_consecutive(nums))
# output is 98,99,100,101 so Length = 4
