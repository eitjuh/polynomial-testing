import galois

# BN254 scalar field (alt_bn128 curve order)
p = 21888242871839275222246405745257275088548364400416034343698204186575808495617

print("Initializing GF(p)... (this can take a while)")
GF = galois.GF(p)

# Counterexample: x=0, y≠0, z=-y
#   x + y + z = 0 + y + (-y) = 0
#   x * y * z = 0  (because x = 0)
# but y and z are both nonzero.
x = GF(0)
y = GF(1)
z = GF(p - 1)  # -1 mod p

print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
print()

print(f"x + y + z = {x + y + z}")
print(f"x * y * z = {x * y * z}")
print()

assert x + y + z == 0
assert x * y * z == 0
assert not (x == 0 and y == 0 and z == 0)

print("Constraints satisfied, but x, y, z are not all zero.")
