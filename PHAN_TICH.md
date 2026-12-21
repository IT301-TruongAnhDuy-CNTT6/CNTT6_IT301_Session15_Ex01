# Phân tích lỗi: lọc giá thấp đến cao

## 1. Chạy tay mã hiện tại

| Lượt (i) | Các j được xét | min_index cuối lượt | List sau lượt |
|---|---|---:|---|
| 0 | 1, 2, 3, 4, 5, 6 | 1 | [99, 259, 149, 389, 129, 99, 459, 75] |
| 1 | 2, 3, 4, 5, 6 | 0 | [259, 99, 149, 389, 129, 99, 459, 75] |
| 2 | 3, 4, 5, 6 | 5 | [259, 99, 99, 389, 129, 149, 459, 75] |
| 3 | 4, 5, 6 | 4 | [259, 99, 99, 129, 389, 149, 459, 75] |
| 4 | 5, 6 | 5 | [259, 99, 99, 129, 149, 389, 459, 75] |
| 5 | 6 | 0 | [389, 99, 99, 129, 149, 259, 459, 75] |
| 6 | Không có | 0 | [459, 99, 99, 129, 149, 259, 389, 75] |

## 2. Lỗi làm giá 75 không được chọn

Dòng `for j in range(i + 1, n - 1)` không xét chỉ số `n - 1`, tức vị trí cuối cùng của list. Giá 75 nằm ở vị trí 7 nên không được so sánh và không thể được chọn làm giá nhỏ nhất.

Nếu giá nhỏ nhất nằm ở giữa list, vòng lặp vẫn xét đến vị trí đó nên lỗi bỏ sót phần tử cuối có thể chưa biểu hiện. Đây chỉ là việc che khuất lỗi giới hạn vòng lặp; lỗi khởi tạo `min_index` vẫn còn.

## 3. Lỗi kéo phần tử đã xếp trở lại

Dòng `min_index = 0` khiến mỗi lượt đều bắt đầu tìm nhỏ nhất từ đầu toàn bộ list, thay vì từ đầu phần chưa xếp là vị trí `i`.

Lỗi xuất hiện lần đầu ở lượt `i = 1`: `min_index` vẫn là 0, nên lệnh đổi chỗ đưa giá 99 từ phần đã xếp ở vị trí 0 sang vị trí 1, đồng thời đưa 259 về vị trí 0. Phần đã xếp bị thay đổi.

## 4. Lỗi ứng với bước nào của giải thuật

Cả hai lỗi đều nằm ở B3:

- `min_index = 0` sai vì phải coi phần tử đầu của phần chưa xếp là nhỏ nhất, tức `min_index = i`.
- `range(i + 1, n - 1)` sai vì phải xét mọi phần tử sau vị trí `i`, kể cả phần tử cuối; cận đúng là `range(i + 1, n)`.

Bước đổi chỗ B4 dùng đúng cú pháp, nhưng kết quả sai do `min_index` được tìm không đúng.

## 5. Chạy tay sau khi sửa (lượt 1, 2)

- Lượt 1 (`i = 0`): xét `j = 1, 2, 3, 4, 5, 6, 7`; giá nhỏ nhất là 75 tại `min_index = 7`. Sau đổi chỗ: `[75, 99, 149, 389, 129, 99, 459, 259]`.
- Lượt 2 (`i = 1`): xét `j = 2, 3, 4, 5, 6, 7`; giá nhỏ nhất của phần chưa xếp là 99 tại `min_index = 1`. Phần tử đổi chỗ với chính nó ở lượt 2 vì `min_index = i = 1`.

## 6. Số lượt và số phép so sánh

Với `n` sản phẩm, Selection sort có `n - 1` lượt. Số phép so sánh là:

`(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2`.

| Số sản phẩm (n) | Số lượt | Số phép so sánh |
|---:|---:|---:|
| 8 | 7 | 28 |
| 2.000 | 1.999 | 1.999.000 |

Độ phức tạp thời gian là `O(n²)`.

## 7. Vì sao phải chép list

`ranking = prices.copy()` tạo một list mới để sắp xếp, giữ nguyên `prices` theo thứ tự đăng bán.

Nếu dùng `ranking = prices`, hai biến cùng tham chiếu một list. Vì `selection_sort` sắp xếp tại chỗ, dòng in `Giá theo thứ tự đăng bán` cũng sẽ in list đã sắp xếp: `[75, 99, 99, 129, 149, 259, 389, 459]`.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` | `[]` | `[]` |
| `[50]` | `[50]` | `[50]` |
| `[120, 150, 180, 90]` | `[90, 120, 150, 180]` | `[90, 120, 150, 180]` |
| `[20, 10, 20, 5]` | `[5, 10, 20, 20]` | `[5, 10, 20, 20]` |
