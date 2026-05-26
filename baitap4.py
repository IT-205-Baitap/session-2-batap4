print("===== PRE-SURGERY SCREENING SYSTEM =====")

age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))

if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("\nLỖI: Dữ liệu nhập vào không hợp lệ.")

else:
    if age >= 75:
        print("\nTỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi bệnh nhân vượt giới hạn cho phép.")

    elif blood_pressure < 90 or blood_pressure > 140:
        print("\nTỪ CHỐI PHẪU THUẬT")
        print("Lý do: Huyết áp nằm ngoài giới hạn an toàn.")

    elif blood_sugar >= 150:
        print("\nTỪ CHỐI PHẪU THUẬT")
        print("Lý do: Đường huyết quá cao.")

    else:
        print("\nĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        print("Bệnh nhân đạt tất cả tiêu chí an toàn.")