# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Với `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` và `k = 3`:

| Lượt | min_index | List sau lượt |
|---|---|---|
| `i = 0` | `7` (giá `75`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 1` | `1` (giá `99`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 2` | `5` (giá `99`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

Kết quả trả về `[75, 99, 99]` đúng là 3 giá thấp nhất tăng dần, nhưng hàm đã hoán đổi trực tiếp trên list `prices` truyền vào nên thứ tự đăng bán gốc trên trang shop bị xáo trộn.

## 2. Lỗi đổi list gốc

- Dòng `prices[i], prices[min_index] = prices[min_index], prices[i]` làm thay đổi trực tiếp list gốc được truyền vào.
- Cách sửa: tạo một bản sao `arr = prices.copy()` ở đầu hàm và chạy Selection sort trên `arr` thay vì `prices`.

## 3. Lỗi với k âm

- Với `k = -2`, `range(-2)` là rỗng nên vòng `for` chạy **0 lượt**.
- `prices[:-2]` trả về toàn bộ list ngoại trừ 2 phần tử cuối cùng (với list 9 món sẽ trả về 7 phần tử đầu).
- Với `k = 0`, hàm tình cờ đúng vì `range(0)` chạy 0 lượt và `prices[:0]` trả về `[]`.

## 4. Lỗi khi k lớn hơn số món

- Với list 4 món (`len(prices) == 4`) và `k = 10`, lỗi `IndexError: list index out of range` xảy ra ở lượt `i = 4` (lượt thứ 5), tại dòng `prices[i], prices[min_index] = prices[min_index], prices[i]`.
- Nguyên nhân: `range(10)` cho `i` chạy vượt quá chỉ số hợp lệ `0..3` của list.

## 5. Số phép so sánh của k lượt

- Chạy `k` lượt Selection sort trên `n` món tốn:
  $$(n - 1) + (n - 2) + \dots + (n - k) = k \cdot n - \frac{k(k + 1)}{2}$$
- Với `n = 2000`, `k = 5`:
  $$5 \times 2000 - \frac{5 \times 6}{2} = 10000 - 15 = 9{,}985 \text{ phép so sánh}$$
- Nếu xếp cả list bằng Selection sort (`k = n - 1`):
  $$\frac{2000 \times 1999}{2} = 1{,}999{,}000 \text{ phép so sánh}$$
  (nhiều hơn gấp ~200 lần).

## 6. Khi nào chạy k lượt

- Nên chạy `k` lượt khi `k` nhỏ hơn nhiều so với `n` ($k \ll n$).
- Hai cách tốn như nhau khi $k = n - 1$ (hoặc $k \ge n - 1$).

## 7. Bộ nhớ phụ

- Bộ nhớ phụ của hàm sau khi sửa là $O(n)$ do tạo bản sao `arr = prices.copy()`.
- Có thể giữ nguyên list gốc mà không chép cả list bằng cách chỉ lưu một tập/danh sách các chỉ số đã chọn có kích thước tối đa `k` (hoặc dùng max-heap kích thước `k`), khi đó bộ nhớ phụ chỉ là $O(k)$.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `cheapest_k([], 3)` | `[]` | `[]` |
| `cheapest_k([3, 1, 2], 0)` | `[]` | `[]` |
| `cheapest_k([3, 1, 2], -2)` | `[]` | `[]` |
| `cheapest_k([120, 80, 95, 60], 10)` | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| `cheapest_k([259, 99, 149, 389, 129, 99, 459, 75, 199], 3)` | `[75, 99, 99]` | `[75, 99, 99]` |
