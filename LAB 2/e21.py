# Bài 1: Tìm Ước chung lớn nhất (GCD)
def gcd(a, b):
    """Tính ước chung lớn nhất (GCD) bằng Thuật toán Euclid."""
    while b != 0:
        a, b = b, a % b
    return a

def exercise_1():
    print("--- Exercise 1: Greatest Common Divisor ---")
    
    a_input = input("Nhập số a (mặc định 52698): ")
    a = int(a_input) if a_input.strip() else 52698
    
    b_input = input("Nhập số b (mặc định 61430): ")
    b = int(b_input) if b_input.strip() else 61430

    result = gcd(a, b)
    print(f"\nGCD của {a} và {b} là: {result}")

if __name__ == "__main__":
    exercise_1()