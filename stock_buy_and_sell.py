prices = [10, 7, 1, 3, 8, 100]
# output = 8-1 = 7 profit


# def stock(prices):
#     max_profit = 0
#     for i in range(0, len(prices)):
#         for j in range(0, len(prices)):
#             if prices[j] > prices[i]:
#                 max_profit = max(max_profit, prices[j] - prices[i])
#     return max_profit


def stock(price):
    minimum_price = float("inf")
    maximum_price = 0
    for i in range(0, len(price)):
        minimum_price = min(minimum_price, prices[i])
        maximum_price = max(maximum_price, price[i] - minimum_price)
    return maximum_price


print(stock(prices))
