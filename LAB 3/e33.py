# Bài 3: Mô phỏng hệ thống RSA
# Modulus: N = p*q 
# Public key: (N, e)
# Private key: d   
# Decryption: M = C^d mod N
# Encryption: C = M^e mod N
def rsa_keypair(p, q, e=None, d=None):
    """Tính toán và trả về (N, e, d) của hệ thống RSA."""
    N = p * q
    phi_N = (p - 1) * (q - 1)
    
    # Nếu có e, tìm d (nghịch đảo modulo của e theo phi_N)
    if e is not None:
        d = pow(e, -1, phi_N)
    # Nếu có d, tìm e (nghịch đảo modulo của d theo phi_N)
    elif d is not None:
        e = pow(d, -1, phi_N)
        
    return N, e, d

def exercise_3():
    print("--- Exercise 3: RSA Encryption & Decryption ---")
    
    # Test 1
    print("\n[Test 1]")
    p1, q1, e1, M1 = 251, 191, 65537, 26729
    N1, e1, d1 = rsa_keypair(p1, q1, e=e1)
    # Mã hóa: C = M^e mod N
    C1 = pow(M1, e1, N1)
    print(f"Keypair sinh ra -> Public (N, e): ({N1}, {e1}) | Private (d): {d1}")
    print(f"Bản rõ M = {M1} => Bản mã C = {C1}")
    
    # Test 2
    print("\n[Test 2]")
    p2, q2, d2, C2 = 233, 151, 9473, 29600
    N2, e2, d2 = rsa_keypair(p2, q2, d=d2)
    # Giải mã: M = C^d mod N
    M2 = pow(C2, d2, N2)
    print(f"Keypair sinh ra -> Public (N, e): ({N2}, {e2}) | Private (d): {d2}")
    print(f"Bản mã C = {C2} => Bản rõ M = {M2}")

if __name__ == "__main__":
    exercise_3()