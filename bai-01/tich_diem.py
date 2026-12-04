"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills: list[int]) -> int:
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp danh sách không có điểm
    if not bills:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])
    raise NotImplementedError


def count_big(bills: list[int], threshold: int) -> int:
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    if not bills:
        return 0
    count = 1 if bills[0] >= threshold else 0
    return count + count_big(bills[1:], threshold)
    
    raise NotImplementedError


def largest(bills: list[int]) -> int | None:
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    if not bills:
        return None
    largest_rest = largest(bills[1:])
    if largest_rest is None or bills[0] > largest_rest:
        return bills[0]
    return largest_rest


def add_bill(bills: list[int], amount_text: str) -> int:
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    if amount < 1000 or amount > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    bills.append(amount)
    return amount


def tier(points: int) -> str:
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"
