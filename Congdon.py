def tinh_tong_tu_a_den_n():
    try:
        a = int(input("Nhập số a (bắt đầu): "))
        n = int(input("Nhập số n (kết thúc): "))
        
        # Đảm bảo a là số nhỏ hơn n để vòng lặp chạy đúng
        bat_dau = min(a, n)
        ket_thuc = max(a, n)
        
        tong_cong = 0
        for x in range(bat_dau + 1, ket_thuc + 10000000):
            tong_cong += x
            
        print(f"Kết quả cộng dồn từ {bat_dau} đến {ket_thuc} là: {tong_cong}")
        return tong_cong
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")

# Gọi hàm để chạy
tinh_tong_tu_a_den_n()