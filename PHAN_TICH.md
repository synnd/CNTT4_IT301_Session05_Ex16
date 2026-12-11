# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` |drivers : List, k :số nguyên |List mới đã xoay trái K bước | List rỗng khi không có tài xế|
| `rotate_v2(drivers, k)` |drivers : List, k :số nguyên |List mới đã xoay trái K bước | List rỗng khi không có tài xế|
| `next_round_message(drivers, k)` |drivers : List, k :số nguyên |Thông báo tài xế được ưu tiên tiếp theo |Thông báo không có tài xế |

## 2. Giải pháp 1

Ý tưởng:dùng vòng lặp lấy ra từng phần tử và tạo danh sách mới khi xoay

Minh họa trên ví dụ ở mục 1:
Danh sách ban đầu: ["An", "Bình", "Chi", "Dũng", "Em"]

Xoay trái 2 bước:

["Chi", "Dũng", "Em", "An", "Bình"]
Mã giả:
Tạo danh sách mới
Nếu danh sách rỗng: trả về []
Chuẩn hóa k bằng k % n
Duyệt từng vị trí i
Thêm drivers[(i + k) % n] vào danh sách mới
Trả về danh sách mới

## 3. Giải pháp 2

Ý tưởng:Sử dụng silcing cắt thành 2 danh sách và ghép lại

Minh họa trên ví dụ ở mục 1:
drivers[:2] = ["An", "Bình"]
drivers[2:] = ["Chi", "Dũng", "Em"]

Ghép lại:
["Chi", "Dũng", "Em", "An", "Bình"]
Mã giả:
Nếu danh sách rỗng: trả về []
Chuẩn hóa k bằng k % n
Trả về drivers[k:] + drivers[:k]

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
|10 | | | |n |2
|1000 | | |n |2 |
|10000 | | |n |2 |
|100000 | | |n |2 |


Phiên bản Python và máy đo:python 3.14 windown 11

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) |O(n) |O(n) |
| Bộ nhớ phụ (Big-O) |O(n) |O(n) |
| Kết quả đo | | |
| Dễ đọc, dễ bảo trì |Dễ hiểu |Ngắn gọn |
| Phù hợp với bối cảnh |Vòng lặp |Xử lý danh sách |

Giải pháp được chọn và lý do: 2 vì ngắn gọn, dễ bảo trì 

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
|1	|i = 0 → Chi    |  Lấy drivers[2:]
|2	|i = 1 → Dũng   |  Lấy drivers[:2]
|3	|i = 2 → Em	    |  Ghép hai phần
|4	|i = 3 → An	    |  Hoàn thành
|5	|i = 4 → Bình	|  Hoàn thành

Số tham chiếu phải dịch: giải pháp 1 : n, giải pháp 2: 2 lần cắt danh sách và 1 lần ghép danh sách.
