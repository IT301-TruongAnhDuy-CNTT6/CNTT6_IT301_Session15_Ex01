def selection_sort(prices):
    n = len(prices)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if prices[j] < prices[min_index]:
                min_index = j
        prices[i], prices[min_index] = prices[min_index], prices[i]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75]
    ranking = prices.copy()
    selection_sort(ranking)
    print("Giá theo thứ tự đăng bán:", prices)
    print("Giá thấp đến cao:", ranking)
    print("3 giá thấp nhất:", ranking[:3])
