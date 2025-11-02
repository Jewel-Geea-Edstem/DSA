nums = [55, 32, -97, 99, 3, 67, -3000, 99]
nums2 = [10, 5, 20]
# output should be 67


# def second_largest_element(nums):
#     nums.sort()
#     n = len(nums) - 2
#     return nums[n]


# def second_largest_element(nums):
#     largest = float("-inf")
#     second_largest = float("-inf")
#     for items in nums:
#         largest = max(largest, items)
#     for items in nums:
#         if second_largest < items and items != largest:
#             second_largest = items
#     return second_largest


def second_largest_element(nums):
    largest, second_largest_element = float("-inf"), float("-inf")
    for items in nums:
        if items > largest:
            second_largest_element = largest
            largest = items
        elif items > second_largest_element and items != largest:
            second_largest_element = items
    return second_largest_element


print(second_largest_element(nums))
