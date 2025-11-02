nums = [55, 32, -97, 99, 3, 67]
maxi = float("-inf")
# for items in nums:
#     if max < items:
#         max = items

# print("the greatest element is ", max)

print(maxi)
for items in nums:
    maxi = max(maxi, items)

print("maximum is ", maxi)
