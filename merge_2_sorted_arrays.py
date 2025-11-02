from typing import List

nums1 = [4, 5, 7, 7, 7]
nums2 = [3, 4, 6, 8]
result = []


def sortedArray(a: List[int], b: List[int]) -> List[int]:
    i = 0
    j = 0
    result = []
    n, m = len(a), len(b)
    while i < n and j < m:
        if a[i] <= b[j]:
            if len(result) == 0 or a[i] != result[-1]:
                result.append(a[i])
            i += 1
        else:
            if len(result) == 0 or b[j] != result[-1]:
                result.append(b[j])
            j += 1
    while i < n:
        if len(result) == 0 or a[i] != result[-1]:
            result.append(a[i])
        i += 1
    while j < m:
        if len(result) == 0 or b[j] != result[-1]:
            result.append(b[j])
        j += 1
    return result


print(sortedArray(nums1, nums2))
