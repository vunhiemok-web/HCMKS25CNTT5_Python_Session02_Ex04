
# INPUT:
#  age (Tuổi)                     -> int
#  blood_pressure (Huyết áp)      -> int
#  blood_sugar (Đường huyết)      -> int

# OUTPUT:
#  "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# hoặc
#  "TỪ CHỐI PHẪU THUẬT"
# hoặc
#  "Dữ liệu nhập vào không hợp lệ"

# if age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
#     print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
# else:
#     print("TỪ CHỐI PHẪU THUẬT")

# Ưu điểm:
#  Code ngắn
#  Dễ viết
#
# Nhược điểm:
#  Khó biết bệnh nhân trượt tiêu chí nào
#  Thông báo chưa chi tiết

# if age < 75:
#     if 90 <= blood_pressure <= 140:
#         if blood_sugar < 150:
#             print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
#         else:
#             print("Đường huyết không đạt")
#     else:
#         print("Huyết áp không đạt")
# else:
#     print("Tuổi không đạt")

# Ưu điểm:
# - Báo lỗi chi tiết
# - Giá trị y khoa tốt hơn
# - Dễ kiểm tra nguyên nhân bị từ chối
#
# Nhược điểm:
# - Code dài hơn
# - Nhiều thụt lề


#  Tiêu chí             | Flat Logic        | Nested If         

#  Độ ngắn gọn          | Tốt               | Trung bình        
#  Độ dễ đọc            | Dễ                | Khó hơn           
#  Độ chi tiết lỗi      | Thấp              | Cao               
#  Giá trị y khoa       | Trung bình        | Tốt               
#  Khả năng mở rộng     | Trung bình        | Tốt               
# Chọn: Nested If

# Lý do:
#  Cho biết bệnh nhân bị loại ở tiêu chí nào
#  Phù hợp hệ thống y khoa thực tế
#  Dễ bảo trì và mở rộng sau này
#
# Trade-off:
#  Code dài hơn
#  Nhiều cấp thụt lề hơn

print("===== HỆ THỐNG SÀNG LỌC TIỀN PHẪU THUẬT =====")


age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))


if age < 0 or blood_pressure < 0 or blood_sugar < 0:

    print("Dữ liệu nhập vào không hợp lệ")

else:

    if age < 75:

        if 90 <= blood_pressure <= 140:

            if blood_sugar < 150:

                print("\nKẾT QUẢ:")
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

            else:

                print("\nKẾT QUẢ:")
                print("TỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết vượt mức an toàn")

        else:

            print("\nKẾT QUẢ:")
            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp không nằm trong khoảng 90-140 mmHg")

    else:

        print("\nKẾT QUẢ:")
        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi bệnh nhân vượt giới hạn cho phép")