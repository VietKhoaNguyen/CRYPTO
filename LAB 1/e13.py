#Bài 3: Giải mã thông điệp XORBài này kết hợp cả ASCII và phép XOR. 
# Phép XOR có tính chất đảo nghịch: nếu C = P XOR K, thì P = C XOR K. 
# Ta áp dụng nguyên lý này với khóa k=10.
def exercise_3():
    print("--- Exercise 3 ---")
    # Tập hợp B mặc định
    default_B = [99, 100, 126, 120, 101, 56, 105, 120, 115, 122, 126, 101, 113, 59, 121, 
                 126, 57, 122, 85, 58, 100, 85, 96, 58, 127, 120, 100, 57, 115, 119]
    
    user_input = input("Nhập các số cách nhau bởi dấu phẩy (hoặc nhấn Enter để dùng mảng B mặc định): ")
    if user_input.strip():
        B = [int(x.strip()) for x in user_input.split(',')]
    else:
        B = default_B
        
    k_input = input("Nhập giá trị k (mặc định là 10): ")
    k = int(k_input) if k_input.strip() else 10

    # Khôi phục số gốc bằng cách XOR lại với k, sau đó chuyển thành ký tự ASCII
    message = "".join([chr(c ^ k) for c in B])
    
    print("\nThông điệp ẩn là:")
    print(message)

if __name__ == "__main__":
    exercise_3()