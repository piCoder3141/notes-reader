"""Checks printed arithmetic: in every formula of plain numbers, each side of '=' must agree.

Inputs shown with decimals may have been rounded, so each side is compared within the
range that rounding allows. A percent result may be written as 7.5\\% for 0.075 or 7.5.
"""
import math, re

TOK = re.compile(r'\d+(?:\{,\}\d{3})*(?:\.\d+)?|\d*\.\d+')


def to_py(t):
    t = re.sub(r'\\tfrac|\\dfrac', r'\\frac', t)
    t = t.replace('\\left', '').replace('\\right', '').replace('\\,', '').replace('\\;', '')
    for _ in range(6):
        t = re.sub(r'\\frac\{((?:[^{}]|\{,\})*)\}\{((?:[^{}]|\{,\})*)\}', r'((\1)/(\2))', t)
        t = re.sub(r'\\sqrt\{((?:[^{}]|\{,\})*)\}', r'SQ(\1)', t)
        t = re.sub(r'\^\{((?:[^{}]|\{,\})*)\}', r'**(\1)', t)
    t = re.sub(r'\\ln\s*(\d[\d.]*)', r'LN(\1)', t)
    t = re.sub(r'\^(\d)', r'**\1', t)
    t = t.replace('\\times', '*').replace('[', '(').replace(']', ')')
    t = re.sub(r'\be\*\*', 'E**', t)
    return t


def interval(t):
    """(value, lo, hi) of a numeric expression, or None if it is not purely numeric."""
    pct = '\\%' in t
    s = to_py(t.replace('\\%', '')).strip().rstrip('.,;')
    s = re.sub(r'(?<=[\d)])\s*(?=\()', '*', s)
    s = re.sub(r'\)\s*(?=\d)', ')*', s)
    if not s or re.search(r'[^\d\s.,+\-*/(){}ESQLN]', s):
        return None
    vals = []
    nums = [(m.start(), m.end(), m.group()) for m in TOK.finditer(s)]

    def ev(shift):
        out, last = '', 0
        for i, (a, b, g) in enumerate(nums):
            v = float(g.replace('{,}', ''))
            dp = len(g.split('.')[1]) if '.' in g else 0
            if dp and i in shift:
                v += shift[i] * .5 * 10 ** -dp
            out += s[last:a] + repr(v)
            last = b
        return eval(out + s[last:], {'SQ': math.sqrt, 'LN': math.log, 'E': math.e, '__builtins__': {}})
    try:
        base = ev({})
        err = 0
        for i in range(len(nums)):
            err += max(abs(ev({i: 1}) - base), abs(ev({i: -1}) - base))
        if pct and len(nums) == 1 and '.' not in nums[0][2]:
            err = .5
        return base, base - err * 1.02 - 1e-9, base + err * 1.02 + 1e-9, pct
    except Exception:
        return None


def check(tex):
    """Returns a list of problems in one formula."""
    parts = re.split(r'(?<![<>\\])=|\\approx', tex)
    if len(parts) < 2 or re.search(r'\\sum|\\prod|_', tex):
        return []
    out, prev = [], None
    for p in parts:
        cur = interval(p)
        if cur and prev:
            ok = False
            for k in ((1, 1), (100, 1), (1, 100)) if (cur[3] or prev[3]) else ((1, 1),):
                a = (prev[1] * k[0], prev[2] * k[0])
                b = (cur[1] * k[1], cur[2] * k[1])
                if a[0] <= b[1] and b[0] <= a[1]:
                    ok = True
            if not ok:
                out.append('%.6g is not %.6g' % (prev[0], cur[0]))
        prev = cur
    return out
