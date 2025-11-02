# Please change the array in-place
class Solution:
    def insertionSort(self, arr):
        # Start from the second element; first element is a sorted sub-array of length 1
        for i in range(1, len(arr)):
            key = arr[i]  # element we want to insert
            j = i - 1  # index that scans the sorted part (left side)

            # Shift larger elements one step to the right
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1

            # Place 'key' into its correct spot
            arr[j + 1] = key
        return arr


nums = [4, 5, 1, 2, 3]

solution = Solution()
print(solution.insertionSort(nums))
