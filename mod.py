import re
from math import gcd

# -------------------------
# Extended Euclidean Algorithm
# -------------------------
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y

def mod_inverse(a, m):
    a %= m
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError(f"No modular inverse for {a} mod {m}")
    return x % m

def mod_pow(base, exp, mod):
    base %= mod
    if exp >= 0:
        return pow(base, exp, mod)
    else:
        inv = mod_inverse(base, mod)
        return pow(inv, -exp, mod)

# -------------------------
# Expression Processing
# -------------------------

def preprocess_expression(expr, mod):

    # Replace exponent: a ^ b  → mod_pow(a,b,mod)
    expr = re.sub(
        r'(\([^()]+\)|-?\d+)\s*\^\s*(\([^()]+\)|-?\d+)',
        lambda m: f"mod_pow({m.group(1)},{m.group(2)},{mod})",
        expr
    )

    # Replace division: a / b → a * mod_inverse(b,mod)
    expr = re.sub(
        r'(\([^()]+\)|-?\d+)\s*/\s*(\([^()]+\)|-?\d+)',
        lambda m: f"({m.group(1)}*mod_inverse({m.group(2)},{mod}))",
        expr
    )

    return expr

def evaluate_mod_expression(input_str):
    if "mod" not in input_str:
        raise ValueError("Expression must contain 'mod'")

    expr_part, mod_part = input_str.split("mod")
    mod = int(mod_part.strip())
    expr = expr_part.strip()

    expr = preprocess_expression(expr, mod)

    # Apply modulo to final result
    expr = f"({expr}) % {mod}"

    allowed_names = {
        "mod_inverse": mod_inverse,
        "mod_pow": mod_pow,
    }

    return eval(expr, {"__builtins__": None}, allowed_names)


# -------------------------
# Main Loop
# -------------------------
if __name__ == "__main__":
    print("Modular Arithmetic Calculator (Advanced)")
    print("Example: (-14547)*(211)^(-1) mod 862")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input(">>> ")
        if user_input.lower() == "exit":
            break
        try:
            result = evaluate_mod_expression(user_input)
            print("Result:", result)
        except Exception as e:
            print("Error:", e)