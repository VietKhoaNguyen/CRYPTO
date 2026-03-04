# Bài 2: Tìm các cặp số nguyên tố cùng nhau (Relatively Prime)
# Hai số relatively prime/coprime <=> GCD của chúng bằng 1. 
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def exercise_2():
    print("--- Exercise 2: Relatively Prime Pairs ---")
    
    default_A = [290345, 218585, 143231, 164172, 155768, 423151, 239707, 153544, 287390, 480837]
    user_input = input("Nhập mảng các số cách nhau bởi dấu phẩy (hoặc nhấn Enter để dùng mảng mặc định): ")
    
    if user_input.strip():
        A = [int(x.strip()) for x in user_input.split(',')]
    else:
        A = default_A

    coprime_pairs = []
    
    # Duyệt qua tất cả các cặp số trong tập hợp
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            if gcd(A[i], A[j]) == 1:
                coprime_pairs.append((A[i], A[j]))

    print(f"\nTìm thấy {len(coprime_pairs)} cặp số nguyên tố cùng nhau:")
    for pair in coprime_pairs:
        print(pair)

if __name__ == "__main__":
    exercise_2()