# Bài 1: Chuyển đổi Chuỗi thành Số nguyên (String to Integer)
def exercise_1():
    print("--- Exercise 1: String to Integer ---")
    message = "flow"
    
    # Chuyển đổi chuỗi thành mảng byte dựa trên bảng mã ASCII
    message_bytes = message.encode('ascii')
    
    # Chuyển mảng byte thành số nguyên (dùng byte order là 'big' - byte lớn nhất đứng trước)
    message_int = int.from_bytes(message_bytes, byteorder='big')
    
    print(f"Thông điệp ban đầu: '{message}'")
    print(f"Số nguyên tương ứng: {message_int}")

if __name__ == "__main__":
    exercise_1()