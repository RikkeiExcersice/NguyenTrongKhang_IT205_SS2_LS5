age = int(input("Nhập tuổi bệnh nhân: "))
bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
sugar = int(input("Nhập đường huyết (mg/dL): "))

if age < 0 or bp < 0 or sugar < 0:
    print("LỖI: Dữ liệu nhập vào không hợp lệ (không được là số âm)!")
else:
    if age >= 75:
        print("TỪ CHỐI PHẪU THUẬT: Tuổi vượt quá giới hạn an toàn (>= 75).")
    elif not (90 <= bp <= 140):
        print("TỪ CHỐI PHẪU THUẬT: Huyết áp tâm thu ngoài khoảng an toàn (90 - 140 mmHg).")
    elif sugar >= 150:
        print("TỪ CHỐI PHẪU THUẬT: Đường huyết vượt ngưỡng an toàn (>= 150 mg/dL).")
    else:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT.")
