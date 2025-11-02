nums = [3, 9, 5, 6, 7, 2]
n = len(nums)
k = 1
# nums[:] = nums[n - k : n : 1] + nums[0 : n - k]
modulus = k % n
# for _ in range(0, modulus):
#     e = nums.pop()
#     nums.insert(0, e)


def reverse(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


reverse(nums, n - k, n - 1)
reverse(nums, 0, n - k - 1)
reverse(nums, 0, n - 1)

print(nums)
