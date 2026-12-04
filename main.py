"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def find_customer(customers, code):
    """Tìm hộ theo mã (không phân biệt hoa thường); không có thì báo ValueError."""
    code = code.strip().upper()
    for customer in customers:
        if customer[0] == code:
            return customer
    raise ValueError(f"Không có khách hàng {code}")


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for customer in customers:
            kwh = usage(customer)
            print(f"{customer[0]} | {customer[1]} | {kwh} kWh | {money(bill(kwh, TIERS))}")
    elif choice == "2":
        customer = find_customer(customers, input("Mã khách hàng: "))
        parts = breakdown(usage(customer), TIERS)
        if parts == []:
            print("Tháng này không dùng điện.")
        for level, kwh, amount in parts:
            print(f"Bậc {level}: {kwh} kWh = {money(amount)}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    customers = make_customers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:                    # hết dữ liệu nhập thì thoát êm
            break
        if choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break
        try:
            if choice == "1":
                view_menu(customers)
            elif choice == "2":
                code = input("Mã khách hàng: ")
                reading_text = input("Chỉ số mới: ")
                customer = update_reading(customers, code, reading_text)
                kwh = usage(customer)
                print(f"Đã ghi {customer[0]}: {kwh} kWh, {money(bill(kwh, TIERS))}.")
            elif choice == "3":
                print(f"Tổng tiền điện cả tổ: {money(total_bill(customers, TIERS))}")
            elif choice == "4":
                top = top_user(customers)
                if top is None:
                    print("Chưa có hộ nào.")
                else:
                    print(f"Dùng nhiều nhất: {top[0]} - {top[1]} ({usage(top)} kWh)")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()