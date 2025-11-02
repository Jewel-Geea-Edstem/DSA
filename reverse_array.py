num = [5, 7, 3, 2, 6, 1, 5, 9]
left = 2
right = 5

# Using recursion
# def reverse_array(num, left, right):
#     if left >= right:
#         return num
#     temp = num[left]
#     num[left] = num[right]
#     num[right] = temp
#     return reverse_array(num, left + 1, right - 1)


# Using while loop
def reverse_array(num, left, right):
    while left <= right:
        num[left], num[right] = num[right], num[left]
        left += 1
        right - +1
        return num


print(reverse_array(num, left, right))
