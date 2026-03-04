# Bài 2: Giải mã thông điệp ẩn (ASCII)
# Mỗi con số trong mảng đại diện cho mã ASCII của một ký tự. 
# Ta chỉ cần ép kiểu từ số nguyên sang ký tự (char)
def exercise_2():
    print("--- Exercise 2 ---")
    # Tập hợp A mặc định từ đề bài
    default_A = [105, 110, 116, 114, 111, 50, 99, 114, 121, 112, 116, 111, 123, 119, 51, 
                 108, 99, 48, 109, 51, 95, 116, 48, 95, 106, 48, 117, 114, 110, 51, 121, 125]
    
    user_input = input("Nhập các số cách nhau bởi dấu phẩy (hoặc nhấn Enter để dùng mảng A mặc định): ")
    if user_input.strip():
        A = [int(x.strip()) for x in user_input.split(',')]
    else:
        A = default_A

    # Chuyển đổi mã ASCII thành ký tự và ghép lại thành chuỗi
    message = "".join([chr(c) for c in A])
    
    print("\nThông điệp ẩn là:")
    print(message)

if __name__ == "__main__":
    exercise_2()