"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    if len(orders) == 0:
        print("Danh sách trống")
        return 
    for i in range(len(orders)):
        print(f"{i+1}. {format_order(orders[i])}")
    count,total = total_cod(orders)
    print(f"Tổng: {count} đơn, thu hộ {money(total)}")

def add_menu(orders):
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        order = add_order(orders, code, name, district, cod_text)
        print(f"Đã thêm đơn {order[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")

def find_menu(orders):
    code = input("Nhập mã đơn: ")
    order, steps = find_order(orders, code)
    if order is not None:
        print(f"Tìm thấy: {format_order(order)} (đã so sánh {steps} mã).")
    else:
        print(f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {steps} mã).")
def district_menu(orders):
    district = input("Nhập tên quận: ").strip()
    if district == "":
        print("Lỗi: Quận không được để trống")
        return
    count = count_by_district(orders, district)
    print(f"Quận {district} có {count} đơn.")

def main():
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5):").strip()
        match choice:
            case "1":
                show_orders(orders)
            case "2":
                add_menu(orders)
            case "3":
                find_menu(orders)
            case "4":
                district_menu(orders)
            case "5":
                print("Đã lưu ca làm việc. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")



if __name__ == "__main__":
    main()
