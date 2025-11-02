s = "malayalam"
flag = False
left = 0
right = len(s) - 1
# using recursion
# def func(s, left, right):
#     if left>=right:
#         return True
#     if s[left]!=s[right]:
#         return False

#     func(s,left+1,right-1)


# using while loop
def func(s, left, right):
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


print(func(s, left, right))
