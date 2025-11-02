nums = [5, 33, 4, 3, 2, 1, 99, -1]


def bubble_sort(nums):
    n = len(nums)

    second_last_index = n - 2
    for i in range(second_last_index, -1, -1):
        is_swap = False
        for j in range(i + 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                is_swap = True
        if not is_swap:
            break
    return nums


print(bubble_sort(nums))
