"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    if kwh <= 0 or tiers == []:             # cơ sở: hết điện hoặc hết bậc
        return 0
    limit, price = tiers[0]                 # bậc đầu tiên còn lại
    if limit is None or kwh <= limit:       # bậc này chứa hết phần còn lại
        take = kwh
    else:                                   # chỉ lấy đủ số kWh của bậc
        take = limit
    return take * price + bill(kwh - take, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    if kwh <= 0 or tiers == []:             # cơ sở: không còn gì để chia
        return []
    limit, price = tiers[0]
    if limit is None or kwh <= limit:
        take = kwh
    else:
        take = limit
    # bậc hiện tại đứng trước, các bậc sau nối vào, số bậc tăng thêm 1
    return [(level, take, take * price)] + breakdown(kwh - take, tiers[1:], level + 1)


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    if customers == []:                     # cơ sở: không còn hộ nào
        return 0
    return bill(usage(customers[0]), tiers) + total_bill(customers[1:], tiers)


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    if customers == []:                     # rỗng: không có hộ nào
        return None
    if len(customers) == 1:                 # cơ sở: một hộ thì hộ đó nhiều nhất
        return customers[0]
    best = top_user(customers[1:])          # hộ nhiều nhất trong phần phía sau
    if usage(customers[0]) >= usage(best):  # dấu bằng: hòa thì lấy hộ đứng trước
        return customers[0]
    return best


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    code = code.strip().upper()
    found = None
    for customer in customers:
        if customer[0] == code:
            found = customer
    if found is None:
        raise ValueError(f"Không có khách hàng {code}")
    text = reading_text.strip()
    if not (text.isascii() and text.isdigit()):
        raise ValueError("Chỉ số phải là số nguyên không âm")
    reading = int(text)
    if reading < found[2]:
        raise ValueError(f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({found[2]})")
    found[3] = reading                      # chỉ ghi sau khi mọi kiểm tra đã qua
    return found