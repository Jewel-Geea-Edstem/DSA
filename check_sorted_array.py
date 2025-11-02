nums = [1, 2, 3]
nums2 = [1, 2, 4, 5, 6, -9]


def check_sorted_array(nums):
    for i in range(1, len(nums)):
        if nums[i - 1] > nums[i]:
            return False
    return True


print(check_sorted_array(nums2))
