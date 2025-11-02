nums = [10, 20, 36, 25, 1]
search_key = 25


def linear_search(nums, search_key):
    for i in range(0, len(nums)):
        if nums[i] == search_key:
            return i
    return -1


print(linear_search(nums, search_key))
