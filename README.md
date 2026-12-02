# Laboratory Work no. 4 - Block ciphers. The DES algorithm

Task number = n mod 11 = 8 mod 11 = **8**

**Task 2.8.** Compute R(i) for round i of the DES algorithm if L(i-1) and the result of the S-boxes are known.

In every round of DES:

```
L(i) = R(i-1)
R(i) = L(i-1) XOR f(R(i-1), K(i))
f(R(i-1), K(i)) = P( S1(B1) S2(B2) ... S8(B8) )
```

So, knowing the output of the S-boxes, the program:
1. shows the output of each S-box (4 bits);
2. applies the permutation P (the table and every bit are printed);
3. computes R(i) = L(i-1) XOR f and shows it in binary and hex.

The input data can be entered by the user (32 bits in binary or 8 hex digits) or generated randomly.

## How to run

```
python des_task8.py
```

Test example (round 1):
L0 = `CC00CCFF`, S-box output = `5C82B597` gives f = `234AA9BB` and R1 = `EF4A6544`.
