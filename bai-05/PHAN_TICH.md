# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư | Chọn `1` | `Số dư: <tiền> (tính bằng <cách>, <n> giao dịch)`; khoản chi lớn nhất nếu n<=500 | Lịch sử dài dùng vòng lặp; không có khoản chi: `Không có khoản chi.` |
| 2. Nạp/chi | Loại và số tiền | `Đã ghi ZPxxx. Số dư: <tiền>` | Sai loại, số tiền không dương, hoặc chi quá số dư |
| 3. Nạp lịch sử dài | Chọn `3` | `Đã nạp lịch sử <n> giao dịch.` | Không có |
| 4. Đo hai bản | Chọn `4` | Bảng n và ms; dòng kết quả đệ quy với 5000 | Không có |
| 5. Thoát | Chọn `5` | `Đã đăng xuất ví. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Mỗi lượt đọc lựa chọn, chuyển sang nghiệp vụ tương ứng. `balance` kiểm tra độ dài: <=500 dùng `net_rec`, ngược lại dùng `net_loop`. `summary` chỉ tìm khoản chi lớn nhất cho lịch sử ngắn để tránh đệ quy sâu.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch:

`net_rec(txs,0) -> net_rec(txs,1) -> net_rec(txs,2) -> net_rec(txs,3) -> 0`

Sau đó mỗi khung cộng delta giao dịch tương ứng khi hoàn về.

Số khung cùng lúc với n giao dịch: tối đa n+1 khung (n giao dịch và trường hợp cơ sở). Bộ nhớ phụ O(n).

`sys.getrecursionlimit()` trên máy đo: `1000`.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo:

Phiên bản Python: 3.14.5. Máy đo là môi trường làm bài hiện tại.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.030 | 0.011 |
| 400 | 0.074 | 0.020 |
| 800 | 0.172 | 0.040 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | Giảm tốc và chậm hơn vòng lặp do chi phí lời gọi hàm | Hiệu quả hơn |
| Bộ nhớ phụ | O(n) do call stack | O(1) |
| An toàn với lịch sử dài | Gặp giới hạn đệ quy tại khoảng 1000 tầng | An toàn cho 100.000 giao dịch |

Vì sao không tăng giới hạn đệ quy:

Tăng `sys.setrecursionlimit` chỉ thay ngưỡng phần mềm; không loại bỏ nguy cơ tràn stack C, tiêu thụ thêm bộ nhớ và làm hiệu suất kém. Cách an toàn là giữ đệ quy cho dữ liệu nhỏ và dùng vòng lặp cho dữ liệu dài.
