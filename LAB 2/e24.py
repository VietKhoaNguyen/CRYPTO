# Bài 4: Tìm Nghịch đảo Modulo (Multiplicative Inverse)
def extended_euclidean(a, b):
    """
    Thuật toán Euclid mở rộng.
    Trả về (gcd, x, y) sao cho a*x + b*y = gcd
    """
    if a == 0:
        return b, 0, 1
    else:
        gcd, x1, y1 = extended_euclidean(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd, x, y

def mod_inverse(x, n):
    """Tìm phần tử nghịch đảo của x theo modulo n."""
    gcd, a, b = extended_euclidean(x, n)
    if gcd != 1:
        return None  # Không tồn tại phần tử nghịch đảo nếu gcd khác 1
    else:
        return a % n

def exercise_4():
    print("--- Exercise 4: Multiplicative Inverse ---")
    
    x_input = input("Nhập số x (mặc định 65537): ")
    x = int(x_input) if x_input.strip() else 65537
    
    n_input = input("Nhập modulo N (mặc định 35256): ")
    n = int(n_input) if n_input.strip() else 35256

    inverse = mod_inverse(x, n)
    
    if inverse is not None:
        print(f"\nPhần tử nghịch đảo của {x} theo modulo {n} là: {inverse}")
    else:
        print(f"\nKhông tồn tại phần tử nghịch đảo vì {x} và {n} không nguyên tố cùng nhau.")

if __name__ == "__main__":
    exercise_4()