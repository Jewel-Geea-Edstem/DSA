nums = [1, 0, 2, 4, 3, 0, 0, 3, 5, 1]


# temp = []

# for i in range(0, len(nums)):
#     if nums[i] != 0:
#         temp.append(nums[i])

# for i in range(0, len(temp)):
#     nums[i] = temp[i]

# for i in range(len(temp), len(nums)):
#     nums[i] = 0


def move_zeroes(nums):
    if len(nums) == 1:
        return
    i = 0
    while i < len(nums):
        if nums[i] == 0:
            break
        i += 1
    if i == len(nums):
        return
    j = i + 1
    while j < len(nums):
        if nums[j] != 0:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
        j += 1


move_zeroes(nums)
print(nums)
