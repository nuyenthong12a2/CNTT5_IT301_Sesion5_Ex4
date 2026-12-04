# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1.1 Xem mọi hộ | Không (chọn 1 ở menu phụ) | Mỗi hộ một dòng: `PE001 \| Nguyễn Văn Hòa \| 230 kWh \| 505.350đ` | Hộ không dùng điện: `PE004 \| Đỗ Khánh Vy \| 0 kWh \| 0đ` |
| 1.2 Chi tiết bậc một hộ | Mã khách hàng (chuỗi, không phân biệt hoa thường) | Mỗi bậc một dòng: `Bậc 1: 50 kWh = 94.650đ` | 0 kWh: `Tháng này không dùng điện.`; mã không có: `Lỗi: Không có khách hàng PE009`. Ranh giới: 50 kWh chỉ có bậc 1, 51 kWh có thêm `Bậc 2: 1 kWh`, trên 400 kWh bậc 6 không giới hạn |
| Menu phụ chức năng 1 | Lựa chọn (chuỗi) | Chạy 1.1 hoặc 1.2 | Khác 1 và 2: `Lựa chọn không hợp lệ.` |
| 2. Ghi chỉ số mới | Mã khách hàng (chuỗi), chỉ số mới (chuỗi) | `Đã ghi PE004: 50 kWh, 94.650đ.` | Mã không có: `Lỗi: Không có khách hàng PE009`. Không phải số nguyên không âm: `Lỗi: Chỉ số phải là số nguyên không âm`. Nhỏ hơn chỉ số cũ: `Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (880)`. Dữ liệu giữ nguyên khi có lỗi; chỉ số mới bằng chỉ số cũ thì được |
| 3. Tổng tiền cả tổ | Không | `Tổng tiền điện cả tổ: 1.700.970đ` | Không có |
| 4. Hộ dùng nhiều nhất | Không | `Dùng nhiều nhất: PE003 - Lê Minh Tâm (400 kWh)` | Bằng nhau lấy hộ đứng trước; không có hộ: `Chưa có hộ nào.` |
| 5. Thoát | Không | `Đã chốt sổ ghi điện. Tạm biệt!` | Không có |
| Menu chính | Lựa chọn (chuỗi) | Chạy chức năng rồi in lại menu | Khác 1 đến 5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
customers = make_customers()
lặp mãi:
    in menu chính, đọc lựa chọn
    nếu là "5": in lời chào, thoát vòng lặp
    thử:
        "1": đọc cách xem
                "1": với mỗi hộ in mã | tên | kWh | tiền (bill)
                "2": tìm hộ theo mã -> breakdown(kWh)
                        rỗng: in "Tháng này không dùng điện."
                        ngược lại: in từng bậc
                khác: in "Lựa chọn không hợp lệ."
        "2": đọc mã, chỉ số -> update_reading -> in "Đã ghi ..."
        "3": in total_bill(customers, TIERS)
        "4": top_user(customers) -> in mã, tên, kWh
        khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
    bắt ValueError: in "Lỗi: " + thông báo
```

Hàm nghiệp vụ không gọi `input()`/`print()`; mọi lỗi dữ liệu là `ValueError` và được bắt trong vòng lặp nên chương trình không dừng. Các hàm tính toán chỉ đọc, `update_reading` chỉ ghi sau khi qua hết kiểm tra, nên dữ liệu không đổi khi có lỗi.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| bill | `kwh <= 0` hoặc hết bậc thì trả 0 | Lấy `take` kWh ở bậc đầu (cả phần còn lại nếu vừa trong bậc, hoặc đủ số kWh của bậc), trả `take * giá + bill(kwh - take, tiers[1:])` | Mỗi lần gọi bỏ đi một bậc, danh sách bậc hữu hạn nên sẽ rỗng |
| breakdown | `kwh <= 0` hoặc hết bậc thì trả `[]` | `[(bậc, take, take * giá)] + breakdown(kwh - take, tiers[1:], bậc + 1)` | Như `bill`: mỗi lần bỏ một bậc |
| total_bill | `customers == []` thì trả 0 | `bill(kWh của hộ đầu, tiers) + total_bill(customers[1:], tiers)` | Mỗi lần gọi bỏ một hộ |
| top_user | Rỗng trả `None`; một hộ thì trả hộ đó | Tìm hộ nhiều nhất của phần sau, so với hộ đầu bằng `>=` (hòa thì lấy hộ đứng trước) | Mỗi lần gọi bỏ một hộ, đến khi còn một hộ |

Chạy tay bill(230, TIERS):

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | 230 | (50, 1893) | 50 | 94.650 |
| 2 | 180 | (50, 1956) | 50 | 97.800 |
| 3 | 130 | (100, 2271) | 100 | 227.100 |
| 4 | 30 | (100, 2860) | 30 | 85.800 |
| 5 | 0 | (cơ sở) | 0 | 0 |

Tổng = 94.650 + 97.800 + 227.100 + 85.800 = 505.350đ, khớp ví dụ của đề.

## 4. Độ sâu đệ quy

- **bill** phụ thuộc vào **số bậc**, không phụ thuộc số kWh. Mỗi lần gọi bỏ một bậc nên tối đa 6 bậc cộng một lần gọi cơ sở, tức khoảng 7 tầng, dù dùng 230 hay 230.000 kWh.
- **total_bill** (và `top_user`) phụ thuộc vào **số hộ**, vì mỗi lần gọi bỏ một hộ. Độ sâu khoảng n + 1 tầng (cộng thêm khoảng 7 tầng của `bill` bên trong).
- Tổ có **2.000 hộ** thì cần khoảng 2.001 tầng, vượt giới hạn mặc định 1000 của Python nên báo `RecursionError`. Cách xử lý: tăng giới hạn bằng `sys.setrecursionlimit`, hoặc chia đôi danh sách (tính nửa đầu và nửa sau rồi cộng) để độ sâu chỉ còn khoảng log2(2000) ≈ 11, hoặc dùng vòng lặp.
- Bài kiểm tra 400 hộ vẫn chạy được vì 400 + 7 nhỏ hơn 1000.