# Bài 2: Chuyển đổi Số nguyên thành Chuỗi (Integer to String)
def exercise_2():
    print("--- Exercise 2: Integer to String ---")
    number = 14445
    
    # Tính toán số byte cần thiết để biểu diễn con số này
    # bit_length() trả về số bit, cộng 7 rồi chia 8 để làm tròn lên số byte
    num_bytes = (number.bit_length() + 7) // 8
    
    # Chuyển số nguyên ngược lại thành mảng bytes
    message_bytes = number.to_bytes(num_bytes, byteorder='big')
    
    # Giải mã bytes thành chuỗi ASCII
    message = message_bytes.decode('ascii')
    
    print(f"Số nguyên ban đầu: {number}")
    print(f"Thông điệp tương ứng: '{message}'")

if __name__ == "__main__":
    exercise_2()