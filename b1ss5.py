# Code cũ bị sai vì:
#
# 1. Vòng lặp ngoài duyệt theo tháng
#    -> dữ liệu bị gom theo tháng
#
# 2. Theo yêu cầu nghiệp vụ:
#    Phải hiển thị đủ dữ liệu của từng chi nhánh trước
#
# 3. Vì vậy:
#    - Vòng ngoài phải duyệt chi nhánh
#    - Vòng trong duyệt tháng
#
# 4. Biến revenue trong code cũ
#    chỉ lưu tạm 1 giá trị cuối cùng,
#    không lưu toàn bộ doanh thu.
#
# => Cần dùng list để lưu dữ liệu.


branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

# Danh sách lưu doanh thu
revenues = []

# Nhập dữ liệu đúng thứ tự nghiệp vụ
for branch in range(1, branch_count + 1):

    month_revenues = []

    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        month_revenues.append(revenue)

    revenues.append(month_revenues)

print("-------------- Kết quả --------------")

# Hiển thị báo cáo
for branch in range(1, branch_count + 1):

    for month in range(1, month_count + 1):

        print(
            f"Chi nhánh {branch}, "
            f"tháng {month}: "
            f"{revenues[branch - 1][month - 1]} triệu đồng"
        )