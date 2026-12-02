# Laboratory Work no. 4 - Block ciphers. The DES algorithm
# Task 2.8 (n = 8, 8 mod 11 = 8):
# Compute R(i) for round i of DES, if we know L(i-1) and the result of the S-boxes.
#
# In round i of DES:
#   R(i) = L(i-1) XOR f(R(i-1), K(i))
#   f(R(i-1), K(i)) = P( S1(B1) S2(B2) ... S8(B8) )
# so if we know the output of the S-boxes we only need the permutation P and the XOR.

import random

# permutation P (32 bits -> 32 bits), from the DES standard FIPS 46
P = [16, 7, 20, 21,
     29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2, 8, 24, 14,
     32, 27, 3, 9,
     19, 13, 30, 6,
     22, 11, 4, 25]


def group_bits(bits, size):
    # writes the bits in groups, for example 0101 1100 ...
    result = ""
    for i in range(0, len(bits), size):
        result = result + bits[i:i + size] + " "
    return result.strip()


def hex_to_bin(hex_text):
    result = ""
    for ch in hex_text:
        result = result + bin(int(ch, 16))[2:].zfill(4)
    return result


def bin_to_hex(bits):
    result = ""
    for i in range(0, len(bits), 4):
        result = result + hex(int(bits[i:i + 4], 2))[2:].upper()
    return result


def is_binary(text):
    for ch in text:
        if ch != "0" and ch != "1":
            return False
    return True


def is_hex(text):
    for ch in text.upper():
        if ch not in "0123456789ABCDEF":
            return False
    return True


def read_32_bits(name):
    # the user can enter 32 bits in binary or 8 hex digits
    while True:
        text = input("Enter " + name + " (32 bits in binary or 8 hex digits): ")
        text = text.replace(" ", "")
        if len(text) == 32 and is_binary(text):
            return text
        if len(text) == 8 and is_hex(text):
            return hex_to_bin(text.upper())
        print("Invalid value! You must enter exactly 32 bits (0 and 1) or exactly 8 hex digits (0-9, A-F).")


def random_32_bits():
    bits = ""
    for i in range(32):
        bits = bits + str(random.randint(0, 1))
    return bits


def read_round():
    while True:
        value = input("Enter the round number i (1 - 16): ").strip()
        if value.isdigit() and 1 <= int(value) <= 16:
            return int(value)
        print("Invalid round! The round number must be an integer from 1 to 16.")


def print_table(name, table, columns):
    print(name + ":")
    for i in range(0, len(table), columns):
        line = ""
        for j in range(i, i + columns):
            line = line + str(table[j]).rjust(4)
        print(line)


def permutation_p(bits):
    result = ""
    for i in range(32):
        position = P[i]
        result = result + bits[position - 1]
    return result


def xor(a, b):
    result = ""
    for i in range(len(a)):
        if a[i] == b[i]:
            result = result + "0"
        else:
            result = result + "1"
    return result


def main():
    print("DES - Task 2.8: compute R(i) knowing L(i-1) and the result of the S-boxes")
    print("Formula: R(i) = L(i-1) XOR P(S1(B1)S2(B2)S3(B3)S4(B4)S5(B5)S6(B6)S7(B7)S8(B8))\n")

    i = read_round()

    while True:
        choice = input("1 - enter the data manually, 2 - generate random data: ").strip()
        if choice == "1" or choice == "2":
            break
        print("Invalid option! Please enter 1 or 2.")

    if choice == "1":
        left = read_32_bits("L" + str(i - 1))
        s_output = read_32_bits("the result of the S-boxes")
    else:
        left = random_32_bits()
        s_output = random_32_bits()

    print("\n---------- Input data ----------")
    print("Round i =", i)
    print("L" + str(i - 1) + " =", group_bits(left, 4), " (hex " + bin_to_hex(left) + ")")
    print("S1(B1)...S8(B8) =", group_bits(s_output, 4), " (hex " + bin_to_hex(s_output) + ")")

    print("\n---------- Step 1: the output of each S-box (4 bits each) ----------")
    for j in range(8):
        part = s_output[j * 4:j * 4 + 4]
        print("S" + str(j + 1) + "(B" + str(j + 1) + ") =", part, "=", int(part, 2))

    print("\n---------- Step 2: apply the permutation P ----------")
    print_table("Table P", P, 4)
    print("\nBit j of the result is the bit from position P[j] of the S-boxes output:")
    f = permutation_p(s_output)
    for j in range(32):
        print("bit", str(j + 1).rjust(2), "<- position", str(P[j]).rjust(2), "=", f[j])
    print("\nf = P(S1(B1)...S8(B8)) =", group_bits(f, 4), " (hex " + bin_to_hex(f) + ")")

    print("\n---------- Step 3: R" + str(i) + " = L" + str(i - 1) + " XOR f ----------")
    r = xor(left, f)
    print("L" + str(i - 1) + "  =", group_bits(left, 4))
    print("f   =", group_bits(f, 4))
    print("      ---------------------------------------")
    print("R" + str(i) + "  =", group_bits(r, 4))

    print("\n---------- Result ----------")
    print("R" + str(i) + " =", group_bits(r, 4))
    print("R" + str(i) + " (hex) =", bin_to_hex(r))
    print("Also, L" + str(i) + " = R" + str(i - 1) + " (the right half from the previous round).")


if __name__ == "__main__":
    main()
