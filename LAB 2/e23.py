# Bài 3: Tính lũy thừa nhanh (Square-and-Multiply)
def square_and_multiply(x, e, m):
    """Tính x^e mod m bằng thuật toán Square-and-Multiply."""
    # Rút gọn cơ số ngay từ đầu
    x = x % m
    r = 1
    
    # Chuyển số mũ e sang chuỗi nhị phân (bỏ '0b' ở đầu)
    bin_e = bin(e)[2:]
    
    for bit in bin_e:
        # Bước Square (Bình phương luôn thực hiện)
        r = (r * r) % m
        
        # Bước Multiply (Nhân chỉ thực hiện nếu bit là 1)
        if bit == '1':
            r = (r * x) % m
            
    return r

def exercise_3():
    print("--- Exercise 3: Square and Multiply Algorithm ---")
    
    x_input = input("Nhập cơ số x (mặc định 856): ")
    x = int(x_input) if x_input.strip() else 856
    
    e_input = input("Nhập số mũ e (mặc định 25): ")
    e = int(e_input) if e_input.strip() else 25
    
    m_input = input("Nhập module m (mặc định 7): ")
    m = int(m_input) if m_input.strip() else 7

    result = square_and_multiply(x, e, m)
    print(f"\nKết quả của {x}^{e} mod {m} tính bằng thuật toán là: {result}")

if __name__ == "__main__":
    exercise_3()