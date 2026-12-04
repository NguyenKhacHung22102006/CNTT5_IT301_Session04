# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra/Lấy mã | Mã hoặc 9 chữ số đầu | `Mã <mã> hợp lệ.`, `Mã <mã> sai chữ số kiểm tra.`, hoặc `Mã đầy đủ: JT<10 chữ số>` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; cần đúng 9 chữ số: `Lỗi: Cần đúng 9 chữ số`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Nhận đơn | Mã và người nhận | `Đã nhận <mã> cho <người>. Có <n> đơn.` | Sai mã; mã đã nhận; trống người nhận |
| 3. Kiểm tra lô | Chuỗi mã cách dấu phẩy | `Hợp lệ <a>/<n> mã.`; sai dạng chỉ in `Mã sai: ...` khi có mã sai | Chuỗi rỗng: hợp lệ 0/0 mã, không có dòng mã sai |
| 4. Xem đơn | Chọn `4` | Mỗi dòng `STT. <mã> | <người nhận>` | Không có bẫy riêng |
| 5. Thoát | Chọn `5` | `Đã đóng ca nhận hàng. Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Đọc lựa chọn chính; chức năng 1 mở menu phụ, xử lý kiểm tra hoặc tính check digit; chức năng 2 chuẩn hóa, kiểm tra Luhn, trùng và tên; chức năng 3 tách lô rồi lọc đệ quy; chức năng 4 duyệt đơn; sai dữ liệu được bắt và menu được hỏi lại.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | Chuỗi rỗng; dấu cách/gạch ngang bị bỏ | Chuẩn hóa ký tự đầu rồi gọi trên `text[1:]` | `text` ngắn dần tới chuỗi rỗng |
| luhn_sum | Chuỗi số rỗng | Lấy chữ số cuối, cập nhật cờ gấp đôi theo chiều ngược, cộng và gọi phần đầu | Chuỗi ngắn dần theo `digits[:-1]` |
| invalid_codes | Danh sách rỗng | Chuẩn hóa phần tử đầu, giữ hoặc bỏ tùy hợp lệ, gọi phần còn lại | Danh sách ngắn dần theo `codes[1:]` |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| `luhn_sum("8402193752", False)` ở ký tự cuối `2` | `2` | Không | `2` |
| Cắt còn `840219375`, ký tự cuối `5` | `5` | Có | `10 -> 1` |
| Cắt còn `84021937`, ký tự cuối `7` | `7` | Không | `7` |
| Cắt còn `8402193`, ký tự cuối `3` | `3` | Có | `6` |
| Cắt còn `840219`, ký tự cuối `9` | `9` | Không | `9` |
| Cắt còn `84021`, ký tự cuối `1` | `1` | Có | `2` |
| Cắt còn `8402`, ký tự cuối `2` | `2` | Không | `2` |
| Cắt còn `840`, ký tự cuối `4` | `4` | Có | `8` |
| Cắt còn `84`, ký tự cuối `8` | `8` | Không | `8` |
| Cắt còn `4`, ký tự cuối `4` | `4` | Có | `8` |

## 4. Chi phí chép chuỗi khi cắt text[1:]

Mỗi tầng tạo một chuỗi con có độ dài gần n, n-1, ..., 1. Tổng ký tự chép xấp xỉ n+(n-1)+...+1 = n(n+1)/2, tức O(n^2) về thời gian/chi phí sao chép chuỗi.
