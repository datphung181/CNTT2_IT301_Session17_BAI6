def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy tối đa k lượt Selection sort trên bản sao của list.
    if k <= 0 or not prices:
        return []
    arr = prices.copy()
    limit = min(k, len(arr))
    for i in range(limit):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
