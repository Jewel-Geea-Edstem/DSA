# do the factorial one similar to this 5 = 4x3x2x1


def func(n):
    if n == 0 or 1:
        return 1
    return n * func(n - 1)


factorial = func(0)
print(factorial)
