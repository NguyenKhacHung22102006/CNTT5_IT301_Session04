# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử | Chọn `1` | Số thứ tự, số tiền từng hóa đơn; dòng điểm và hạng | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Chuỗi số tiền | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | Ngoài 1.000-5.000.000 hoặc không phải số nguyên: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3. Đếm lớn | Chuỗi ngưỡng số nguyên dương | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | Ngưỡng sai: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | Chọn `4` | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát | Chọn `5` | `Cảm ơn quý khách. Hẹn gặp lại!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Chương trình tạo lịch sử mẫu, sau đó lặp: in menu, đọc lựa chọn, gọi chức năng tương ứng, tiếp tục hỏi lại khi lựa chọn hoặc dữ liệu sai, thoát khi chọn `5`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | `bills=[]` | Cộng điểm phần đầu với kết quả của phần còn lại | Mỗi tầng bỏ phần tử đầu nên tiến đến danh sách rỗng |
| count_big | `bills=[]` | Cộng 1 hoặc 0 ở phần đầu với kết quả phần còn lại | Mỗi tầng bỏ phần tử đầu nên tiến đến danh sách rỗng |
| largest | `bills=[]`; trường hợp một phần tử được xử lý khi phần còn lại `None` | So sánh phần đầu với phần tử lớn nhất của phần còn lại | Mỗi tầng bỏ phần tử đầu nên tiến đến danh sách rỗng |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

`total_points([45000,120000,59000]) -> 4 + total_points([120000,59000]) -> 12 + total_points([59000]) -> 5 + total_points([]) -> 0`

Kết quả: `4 + 12 + 5 + 0 = 21`.

## 4. Hội viên có 5.000 hóa đơn

Ba hàm tạo khoảng 5.001 khung đệ quy nếu tính cả trường hợp cơ sở. `largest` và `count_big` lần lượt dùng khoảng O(n) bộ nhớ gọi hàm; `total_points` cũng vậy. Python giới hạn đệ quy khoảng 1.000 nên có thể gặp `RecursionError`, dù 5.000 vẫn chưa làm thay đổi dữ liệu.
