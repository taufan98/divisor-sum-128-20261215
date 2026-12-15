# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063): sum of all
positive divisors for up to 128 integers below 2^62, each test under 0.75s.

`main.py` (Python stdlib only) reads `/input/<id>.in` and writes
`/output/<id>.out` (stdin/stdout when no `/input` file, for local testing).
Method: trial division by primes up to 1000, deterministic Miller-Rabin
(2, 7, 61 below 2^32; the 7-base set below 2^64), perfect-square split via
`isqrt`, and Pollard's rho in Brent's form with batched gcd and
deterministic restarts (x^2 + c, c = 1, 2, ...). Sigma is the product of
(p^(e+1) - 1) / (p - 1) over the prime factorisation.

Run locally: `python3 main.py < input.txt`
