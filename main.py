import os
import sys
from math import gcd, isqrt

# Primes up to 1000 by sieve, for trial division.
_s = bytearray(b"\x01") * 1001
_s[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _s[_i]:
        _s[_i * _i :: _i] = b"\x00" * len(_s[_i * _i :: _i])
PRIMES = [i for i, v in enumerate(_s) if v]


def is_prime(n):
    # Deterministic Miller-Rabin: bases 2,7,61 below 2^32, and the
    # known 7-base set below 2^64 (covers every X here, X < 2^62).
    if n < 2:
        return False
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    bases = (2, 7, 61) if n < 4294967296 else (
        2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard's rho, Brent cycle search, gcd batched every 128 steps.
    # Deterministic: polynomial x^2 + c for c = 1, 2, ... until one
    # splits n (some n defeat c = 1 from y = 2 and need the next c).
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


_cache = {}


def sigma(x):
    """Sum of all positive divisors of x (2 <= x < 2^62)."""
    hit = _cache.get(x)
    if hit is not None:
        return hit
    n = x
    out = 1
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            s = 1
            t = 1
            while n % p == 0:
                n //= p
                t *= p
                s += t
            out *= s
            if n == 1:
                break
    if n > 1:
        # Factor what trial division left: primes, perfect squares
        # (split by isqrt, no rho), and the rest by Pollard-Brent.
        stack = [n]
        fac = {}
        while stack:
            m = stack.pop()
            if m == 1:
                continue
            r = isqrt(m)
            if r * r == m:
                stack.append(r)
                stack.append(r)
            elif is_prime(m):
                fac[m] = fac.get(m, 0) + 1
            else:
                d = rho(m)
                stack.append(d)
                stack.append(m // d)
        for p, e in fac.items():
            out *= (pow(p, e + 1) - 1) // (p - 1)
    _cache[x] = out
    return out


def main():
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    ans = "\n".join(str(sigma(x)) for x in nums[1 : 1 + nums[0]]) + "\n"
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(ans)
    else:
        sys.stdout.write(ans)


if __name__ == "__main__":
    main()
