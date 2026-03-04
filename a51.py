def majority(a, b, c):
    return 1 if a + b + c > 1 else 0


def parse_input(value, size):
    value = value.strip()

    # Binary
    if all(c in '01' for c in value):
        bin_str = value.zfill(size)
    else:
        # Decimal
        bin_str = bin(int(value))[2:].zfill(size)

    # Nếu dài hơn size → lấy size bit cuối
    if len(bin_str) > size:
        bin_str = bin_str[-size:]

    return [int(b) for b in bin_str]


def a5_1():

    print("=== A5/1 STREAM CIPHER ===")

    x_input = input("Enter X (binary or decimal): ")
    y_input = input("Enter Y (binary or decimal): ")
    z_input = input("Enter Z (binary or decimal): ")
    n_bits = int(input("Enter number of keystream bits: "))

    X = parse_input(x_input, 19)
    Y = parse_input(y_input, 22)
    Z = parse_input(z_input, 23)

    keystream = []

    print("\n===== INITIAL STATE =====")
    print("X0 =", "".join(map(str, X)))
    print("Y0 =", "".join(map(str, Y)))
    print("Z0 =", "".join(map(str, Z)))

    for r in range(n_bits):

        print(f"\n===== Round {r+1} =====")

        # 1️⃣ Majority
        maj = majority(X[8], Y[10], Z[10])
        print("Majority =", maj)

        # 2️⃣ Keystream
        ks = X[18] ^ Y[21] ^ Z[22]
        keystream.append(ks)
        print(f"r{r+1} =", ks)

        # 3️⃣ Clock decision
        clockX = X[8] == maj
        clockY = Y[10] == maj
        clockZ = Z[10] == maj

        # 4️⃣ Clock
        if clockX:
            new_bit = X[13] ^ X[16] ^ X[17] ^ X[18]
            X.pop()
            X.insert(0, new_bit)

        if clockY:
            new_bit = Y[20] ^ Y[21]
            Y.pop()
            Y.insert(0, new_bit)

        if clockZ:
            new_bit = Z[7] ^ Z[20] ^ Z[21] ^ Z[22]
            Z.pop()
            Z.insert(0, new_bit)

        # 5️⃣ Print new states
        print("X" + str(r+1) + " =", "".join(map(str, X)))
        print("Y" + str(r+1) + " =", "".join(map(str, Y)))
        print("Z" + str(r+1) + " =", "".join(map(str, Z)))

    print("\n===== FINAL RESULT =====")
    print("Keystream =", "".join(map(str, keystream)))


# Run
a5_1()