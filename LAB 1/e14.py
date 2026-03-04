# Bài 4: Thuật toán Keystream A5/1, hàm Majority m = maj(x_8, y_10, z_10) quyết định thanh nào được dịch chuyển (step). 
# Phép tính bit đầu ra là XOR của các bit cuối cùng trên mỗi thanh ghi. 
# Đoạn mã dưới đây mô phỏng chính xác kiến trúc phần cứng của A5/1 vào Python
def to_bit_list(num, length):
    """Chuyển số thập phân thành mảng các bit (độ dài cố định, nhồi thêm 0 ở đầu nếu cần)"""
    bin_str = bin(num)[2:].zfill(length)
    return [int(bit) for bit in bin_str]

def a5_1_keystream(x_val, y_val, z_val, n):
    # Khởi tạo 3 thanh ghi (LFSRs) với độ dài chuẩn của A5/1
    X = to_bit_list(x_val, 19)
    Y = to_bit_list(y_val, 22)
    Z = to_bit_list(z_val, 23)

    keystream = []

    for _ in range(n):
        # 1. Tính bit Majority m dựa trên các bit clock (x8, y10, z10)
        m = (X[8] & Y[10]) | (X[8] & Z[10]) | (Y[10] & Z[10])

        # 2. Kiểm tra thanh ghi nào sẽ dịch chuyển (step)
        step_x = (X[8] == m)
        step_y = (Y[10] == m)
        step_z = (Z[10] == m)

        # 3. Tính bit đầu ra của luồng khóa s = x18 XOR y21 XOR z22
        s = X[18] ^ Y[21] ^ Z[22]
        keystream.append(s)

        # 4. Thực hiện phép dịch chuyển (Shift) và phản hồi (Feedback) cho các thanh ghi
        if step_x:
            # Taps của X: 13, 16, 17, 18
            x_new = X[13] ^ X[16] ^ X[17] ^ X[18]
            X = [x_new] + X[:-1]
        
        if step_y:
            # Taps của Y: 20, 21
            y_new = Y[20] ^ Y[21]
            Y = [y_new] + Y[:-1]
        
        if step_z:
            # Taps của Z: 7, 20, 21, 22
            z_new = Z[7] ^ Z[20] ^ Z[21] ^ Z[22]
            Z = [z_new] + Z[:-1]

    return keystream

def exercise_4():
    print("--- Exercise 4: A5/1 Keystream Generation ---")
    
    # Nhập giá trị đầu vào cho các thanh ghi (hoặc dùng mặc định của đề bài)
    x_input = input("Nhập giá trị thanh ghi X (mặc định 513365): ")
    x_val = int(x_input) if x_input.strip() else 513365
    
    y_input = input("Nhập giá trị thanh ghi Y (mặc định 3355443): ")
    y_val = int(y_input) if y_input.strip() else 3355443
    
    z_input = input("Nhập giá trị thanh ghi Z (mặc định 7401712): ")
    z_val = int(z_input) if z_input.strip() else 7401712
    
    n_input = input("Nhập số bit keystream n cần tạo (mặc định 10): ")
    n = int(n_input) if n_input.strip() else 10

    # Tạo keystream
    ks = a5_1_keystream(x_val, y_val, z_val, n)
    
    print(f"\n{n} bit keystream đầu tiên sinh ra là: {ks}")
    print("Viết liền thành chuỗi: " + "".join(map(str, ks)))

if __name__ == "__main__":
    exercise_4()