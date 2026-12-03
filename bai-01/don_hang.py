SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    count = 0
    total = 0
    for order in orders:
        count = count + 1
        total = total + order[3]
    return count, total


def find_order(orders, code):
    target = code.strip().upper()
    steps = 0
    for order in orders:
        steps = steps + 1
        if order[0] == target:
            return order, steps
    return None, steps


def add_order(orders, code, name, district, cod_text):
    clean_code = code.strip().upper()
    if clean_code == "":
        raise ValueError("Mã đơn không được để trống")
    for order in orders:
        if order[0] == clean_code:
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    clean_name = name.strip()
    if clean_name == "":
        raise ValueError("Người nhận không được để trống")

    clean_district = district.strip()
    if clean_district == "":
        raise ValueError("Quận không được để trống")

    clean_cod = str(cod_text).strip()
    if not clean_cod.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    amount = int(clean_cod)

    new_order = [clean_code, clean_name, clean_district, amount]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    target = district.strip().lower()
    count = 0
    for order in orders:
        if order[2].strip().lower() == target:
            count = count + 1
    return count