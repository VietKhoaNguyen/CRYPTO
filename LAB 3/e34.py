# Bài 4: Giải mã RSA và khôi phục chuỗi ASCII
# Cho RSA (ciphertext): int
# Modulus: N = p*q 
# Public key: (N, e)
# Private key: d   
# Decryption: M = C^d mod N
# Encryption: C = M^e mod N
def exercise_4():
    print("--- Exercise 4: Full RSA Decryption to String ---")
    
    # Các tham số hệ thống RSA
    C = 412589464
    p = 81401
    q = 27109
    e = 65537
    
    # Bước 1: Tính N và d
    N = p * q
    phi_N = (p - 1) * (q - 1)
    d = pow(e, -1, phi_N)
    
    print(f"Modulus N = {N}")
    print(f"Private key d = {d}")
    
    # Bước 2: Giải mã để tìm bản rõ M (dạng số nguyên)
    # M = C^d mod N
    M = pow(C, d, N)
    print(f"Bản rõ (số nguyên) M = {M}")
    
    # Bước 3: Chuyển đổi số nguyên M thành chuỗi ASCII (Giống bài 2)
    num_bytes = (M.bit_length() + 7) // 8
    message_bytes = M.to_bytes(num_bytes, byteorder='big')
    message = message_bytes.decode('ascii')
    
    print(f"\nThông điệp cuối cùng (dạng văn bản): '{message}'")

if __name__ == "__main__":
    exercise_4()