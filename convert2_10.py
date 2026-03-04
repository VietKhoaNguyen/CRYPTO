# Code chuyển hệ số 10 -> 2 và ngược lại
def decimal_to_binary(n: int) -> str:
    """
    Convert decimal integer to binary string.
    Supports negative numbers.
    """
    if n == 0:
        return "0"
    
    if n < 0:
        return "-" + decimal_to_binary(-n)
    
    result = ""
    while n > 0:
        result = str(n % 2) + result
        n //= 2
    
    return result


def binary_to_decimal(binary_str: str) -> int:
    """
    Convert binary string to decimal integer.
    Supports negative numbers.
    """
    if not binary_str:
        raise ValueError("Empty input")

    # Handle negative
    negative = False
    if binary_str[0] == '-':
        negative = True
        binary_str = binary_str[1:]

    # Validate binary
    if not all(c in '01' for c in binary_str):
        raise ValueError("Invalid binary number (only 0 and 1 allowed)")

    decimal = 0
    for digit in binary_str:
        decimal = decimal * 2 + int(digit)

    return -decimal if negative else decimal


def main():
    print("=== DECIMAL ↔ BINARY CONVERTER ===")
    print("1. Decimal → Binary")
    print("2. Binary → Decimal")
    
    choice = input("Choose option (1 or 2): ").strip()

    if choice == "1":
        try:
            n = int(input("Enter decimal number: "))
            print("Binary:", decimal_to_binary(n))
        except ValueError:
            print("Invalid decimal number.")

    elif choice == "2":
        try:
            b = input("Enter binary number: ").strip()
            print("Decimal:", binary_to_decimal(b))
        except ValueError as e:
            print("Error:", e)

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()