"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    total = 0
    for order in orders:
        total += order[3]
    return len(orders),total


def find_order(orders, code):
    code = code.strip().upper()
    step = 0
    for order in orders:
        step += 1
        if order[0].strip().upper() == code:
            return order,step
    return None,step


def add_order(orders, code, name, district, cod_text):
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()
    cod_text = cod_text.strip()

    if code == "":
        raise ValueError("Mã đơn không được để trống")
    order, steps = find_order(orders, code)
    if order is not None:
        raise ValueError(f"Mã đơn {code} đã tồn tại")
    if name == "":
        raise ValueError("Người nhận không được để trống")
    if district == "":
        raise ValueError("Quận không được để trống")
    try:
        cod = int(cod_text)
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    new_order = [code, name, district, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    district = district.strip().lower()
    count = 0
    for order in orders:
        if order[2].strip().lower() == district:
            count += 1
    return count
