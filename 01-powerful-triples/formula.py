"""Construct triples within a constant times the fourth root. Use integer arithmetic."""
from math import isqrt

def triple(N):
    if N < 6:
        raise ValueError("Use N >= 6.")
    seen = {}
    for j in range(N*N + 1):
        # floor(N*j/sqrt(d)), then split off the integer and box labels
        x, i = divmod(isqrt((N*j)**2 // 8), N)
        y, k = divmod(isqrt((N*j)**2 // 27), N)
        if (i, k) in seen:
            l, u, v = seen[i, k]
            q, a, b = j-l, x-u, y-v
            A, B, C = sorted((q*q, 8*a*a, 27*b*b))
            assert 0 < A < B < C
            assert (C-A)**4 < 17**4 * q*q if q >= 16 else True
            return q, a, b, A, B, C, C-A
        seen[i,k] = (j,x,y)
    raise AssertionError("Missing collision")

if __name__ == '__main__':
    print("N q a b A B C width")
    for N in [6, 8, 10, 12, 16, 20, 32, 64, 128, 256, 512]:
        print(N,*triple(N))
