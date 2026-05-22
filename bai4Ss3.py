ma_so_bi_an = 79

# Lặp tối đa 5 lần
for i in range(1, 6):
    so_doan = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    
    if so_doan == ma_so_bi_an:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        break # Phanh khẩn cấp: Đoán đúng thì thoát vòng lặp ngay
        
    elif so_doan < ma_so_bi_an:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
        
    else:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

# Khối lệnh else của vòng for
else:
    print("=> Bạn đã hết 5 lượt đoán. Chúc may mắn lần sau!")

print("--- TRÒ CHƠI KẾT THÚC ---")