# Bài 1: Chuyển đổi nhị phân và phép toán XOR
def exercise_1():
    print("--- Exercise 1 ---")
    # Nhập giá trị, mặc định là a=123, b=543
    a_input = input("Nhập số a (mặc định 123): ")
    a = int(a_input) if a_input.strip() else 123
    
    b_input = input("Nhập số b (mặc định 543): ")
    b = int(b_input) if b_input.strip() else 543

    # 1. Dạng nhị phân của a
    # Dùng hàm bin() của Python, bỏ đi tiền tố '0b' ở đầu
    bin_a = bin(a)[2:]
    print(f"\n1. Dạng nhị phân của a ({a}) là: {bin_a}")
    bin_b = bin(b)[2:]
    print(f"1. Dạng nhị phân của b ({b}) là: {bin_b}")
    
    # 2. Tính a XOR b
    xor_result = a ^ b
    bin_xor = bin(xor_result)[2:]
    print(f"\n2. a XOR b (dạng nhị phân) là: {bin_xor}")
    print(f"   a XOR b (dạng thập phân) là: {xor_result}")

if __name__ == "__main__":
    exercise_1()