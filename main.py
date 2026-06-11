orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu',  'price': 15000000, 'status': 'Unpaid'},
    {'id': 'HD03', 'name': 'Dai ly Thanh Phat', 'price': 60000000, 'status': 'Paid'},
]


def display_orders(order_list):
    """Nhận vào danh sách đơn hàng, in ra bảng căn lề thẳng hàng. Không trả về giá trị."""
    print("\n" + "=" * 65)
    print("               DANH SÁCH ĐƠN HÀNG ĐẠI LÝ")
    print("=" * 65)

    if not order_list:
        print("  [THÔNG BÁO] Danh sách đơn hàng hiện đang trống.")
        print("=" * 65)
        return

    print(f"  {'Mã ĐH':<8}  {'Tên Đại Lý':<25}  {'Giá Trị (VND)':>15}  {'Trạng Thái':<10}")
    print("-" * 65)
    for order in order_list:
        print(f"  {order['id']:<8}  {order['name']:<25}  {order['price']:>15,}  {order['status']:<10}")
    print("=" * 65)


def add_order(order_list):
    """Nhận vào danh sách đơn hàng, thu thập & validate dữ liệu, kiểm tra trùng mã rồi thêm vào."""
    print("\n" + "=" * 65)
    print("               TẠO MỚI ĐƠN HÀNG ĐẠI LÝ")
    print("=" * 65)

    while True:
        order_id = input("  Nhập mã đơn hàng : ").strip().upper()
        if order_id:
            break
        print("  [LỖI] Mã đơn hàng không được để trống. Vui lòng nhập lại.")

    for order in order_list:
        if order['id'] == order_id:
            print(f"\n  [ERR-01] Mã đơn hàng '{order_id}' đã tồn tại. Thao tác bị hủy.")
            return

    while True:
        name = input("  Nhập tên đại lý  : ").strip()
        if name:
            break
        print("  [LỖI] Tên đại lý không được để trống. Vui lòng nhập lại.")

    while True:
        try:
            price = int(input("  Nhập giá trị (VND): ").strip())
            if price > 0:
                break
            print("  [LỖI] Giá trị đơn hàng phải lớn hơn 0. Vui lòng nhập lại.")
        except ValueError:
            print("  [LỖI] Giá trị đơn hàng phải là số nguyên. Vui lòng nhập lại.")

    new_order = {'id': order_id, 'name': name, 'price': price, 'status': 'Unpaid'}
    order_list.append(new_order)
    print(f"\n  [THÀNH CÔNG] Đơn hàng '{order_id}' đã được tạo mới thành công!")


def update_order_status(order_list):
    """Nhận vào danh sách đơn hàng, tìm theo mã và cập nhật trạng thái thanh toán."""
    print("\n" + "=" * 65)
    print("            CẬP NHẬT TRẠNG THÁI THANH TOÁN")
    print("=" * 65)

    order_id = input("  Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    # Tìm kiếm đơn hàng
    found_order = None
    for order in order_list:
        if order['id'] == order_id:
            found_order = order
            break

    if found_order is None:
        print(f"\n  [ERR-03] Không tìm thấy đơn hàng với mã '{order_id}'.")
        return

    if found_order['status'] == 'Paid':
        print(f"\n  [ERR-04] Đơn hàng '{order_id}' đã ở trạng thái Paid trước đó. Không thể cập nhật.")
        return

    # Cập nhật Unpaid → Paid
    found_order['status'] = 'Paid'
    print(f"\n  [THÀNH CÔNG] Đơn hàng '{order_id}' đã được cập nhật sang trạng thái Paid!")


def calculate_revenue(order_list):
    """
    Nhận vào danh sách đơn hàng.
    Tính tổng doanh thu từ các đơn Paid và áp dụng chiết khấu.
    Return: Tuple (tong_doanh_thu, phan_tram_chiet_khau, tien_chiet_khau)
    """
    total_revenue = sum(order['price'] for order in order_list if order['status'] == 'Paid')

    if total_revenue >= 100_000_000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = total_revenue * discount_percent // 100

    return (total_revenue, discount_percent, discount_amount)


def main():
    """Hàm chính chứa vòng lặp menu, điều phối toàn bộ chương trình."""
    while True:
        print("\n" + "=" * 65)
        print("       HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ - MAIN MENU")
        print("=" * 65)
        print("  [1]  Xem danh sách đơn hàng")
        print("  [2]  Tạo mới đơn hàng đại lý")
        print("  [3]  Cập nhật trạng thái thanh toán")
        print("  [4]  Tính tổng doanh thu & chiết khấu")
        print("  [5]  Thoát chương trình")
        print("-" * 65)

        try:
            choice = int(input("  Nhập lựa chọn của bạn (1-5): ").strip())
        except ValueError:
            print("\n  [LỖI] Vui lòng nhập một số từ 1 đến 5.")
            continue

        if choice == 1:
            display_orders(orders)

        elif choice == 2:
            add_order(orders)

        elif choice == 3:
            update_order_status(orders)

        elif choice == 4:
            total, percent, discount = calculate_revenue(orders)
            print("\n" + "=" * 65)
            print("             KẾT QUẢ DOANH THU & CHIẾT KHẤU")
            print("=" * 65)
            print(f"  Tổng doanh thu (Paid)  : {total:>20,} VND")
            print(f"  Phần trăm chiết khấu   : {percent:>19} %")
            print(f"  Tiền chiết khấu        : {discount:>20,} VND")
            print("-" * 65)
            if percent > 0:
                print(f"  [THÔNG BÁO] Đạt mốc chiết khấu {percent}%! Tiết kiệm {discount:,} VND.")
            else:
                print("  [THÔNG BÁO] Chưa đạt mốc chiết khấu (cần từ 100,000,000 VND).")
            print("=" * 65)

        elif choice == 5:
            print("\n  Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            print("=" * 65)
            break

        else:
            print("\n  [LỖI] Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")

    main()