# # def merge_array(left, right):
# #     result = []
# #     i, j = 0, 0
# #     n, m = len(left), len(right)
# #     while i < n and j < m:
# #         if left[i] <= right[j]:
# #             result.append(left[i])
# #             i += 1
# #         else:
# #             result.append(right[j])
# #             j += 1

# #     if i < n:
# #         while i < n:
# #             result.append(left[i])
# #             i += 1

# #     if j < m:
# #         while j < m:
# #             result.append(right[j])
# #             j += 1
# #     return result


# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     left_array = arr[:mid]
#     right_array = arr[mid:]
#     left = merge_sort(left_array)
#     right = merge_sort(right_array)
#     return merge_array(left, right)


# def merge_array(left, right):
#     i, j = 0, 0
#     n, m = len(left), len(right)
#     result = []
#     while i < n and j < m:
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     if i < n:
#         while i < n:
#             result.append(left[i])
#             i += 1

#     if j < m:
#         while j < m:
#             result.append(right[j])
#             j += 1
#     return result


# # def merge_sort(arr):
# #     if len(arr) <= 1:
# #         return arr
# #     mid = len(arr) // 2
# #     left_arr = arr[:mid]
# #     right_arr = arr[mid:]
# #     left = merge_sort(left_arr)
# #     right = merge_sort(right_arr)
# #     return merge_array(left, right)


def merge_array(left, right):
    i, j = 0, 0
    n, m = len(left), len(right)
    result = []
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    if i < n:
        while i < n:
            result.append(left[i])
            i += 1
    if j < n:
        while j < n:
            result.append(right[j])
            j += 1
    print("result is ", result)
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        print(arr)
        return arr
    mid = len(arr) // 2
    left_array = arr[:mid]
    right_array = arr[mid:]
    # left = merge_sort(left_array)           just trying out new things :)
    # right = merge_sort(right_array)
    # print("left is ", left, "and right is,", right)
    return merge_array(merge_sort(left_array), merge_sort(right_array))


arr = [4, 5, 1, 3, 2, -1, 99]
print(merge_sort(arr))
