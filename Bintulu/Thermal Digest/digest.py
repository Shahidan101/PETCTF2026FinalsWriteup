import sys

p = 10**9 + 7

def compress(a, b):
    n = len(a)
    r = [0] * n
    for i in range(n):
        for j in range(n):
            r[(i + j) % n] = (r[(i + j) % n] + a[i] * b[j]) % p
    return r

def digest(a):
    r = a
    for _ in range(4918):
        r = compress(r, a)
    return r

assert len(sys.argv) == 2 and len(sys.argv[1]) == 32

data = [ord(c) for c in sys.argv[1]]
print(digest(data))
