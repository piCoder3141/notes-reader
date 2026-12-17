"""Small finance helpers used by the numbers in the CFA notes. Rates are decimals per period."""
import math
from math import exp, log, sqrt


def pv(r, cfs):
    """Present value of cash flows at times 1, 2, 3, ..."""
    return sum(c / (1 + r) ** (i + 1) for i, c in enumerate(cfs))


def npv(r, cfs):
    """Net present value with the first cash flow at time 0."""
    return cfs[0] + pv(r, cfs[1:])


def solve(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def irr(cfs, lo=-.9, hi=5):
    return solve(lambda r: npv(r, cfs), lo, hi)


def annuity(r, n):
    return (1 - (1 + r) ** -n) / r


def bond(c, y, n, fv=100):
    """Price of a bond paying c per period for n periods at yield y per period."""
    return c * annuity(y, n) + fv / (1 + y) ** n if y else c * n + fv


def ytm(price, c, n, fv=100):
    return solve(lambda y: bond(c, y, n, fv) - price, -.05, 1)


def macdur(c, y, n, fv=100):
    """Macaulay duration in periods."""
    p = bond(c, y, n, fv)
    return sum((t * (c + (fv if t == n else 0)) / (1 + y) ** t) for t in range(1, n + 1)) / p


def convexity(c, y, n, fv=100):
    """Convexity in periods squared."""
    p = bond(c, y, n, fv)
    return sum(t * (t + 1) * (c + (fv if t == n else 0)) / (1 + y) ** (t + 2) for t in range(1, n + 1)) / p


def ncdf(x):
    return .5 * (1 + math.erf(x / sqrt(2)))
