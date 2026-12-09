#!/usr/bin/env python3
"""pid(name) -> people doc id. Must match the artifact's JS exactly:
n=>{let a=0,b=7;for(const ch of String(n)){const v=ch.codePointAt(0);a=(a*31+v)>>>0;b=(b*131+v)>>>0}return 'p'+a.toString(36)+b.toString(36)}

Usage: python3 scripts/pid.py "Mark Wahlberg" "Jack Reynor"
"""
import sys

_DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def _b36(n: int) -> str:
    if n == 0:
        return "0"
    s = ""
    while n:
        n, r = divmod(n, 36)
        s = _DIGITS[r] + s
    return s


def pid(name: str) -> str:
    a, b = 0, 7
    for ch in str(name):  # Python iterates code points, same as JS for..of
        v = ord(ch)
        a = (a * 31 + v) & 0xFFFFFFFF
        b = (b * 131 + v) & 0xFFFFFFFF
    return "p" + _b36(a) + _b36(b)


def _selftest():
    assert pid("Mark Wahlberg") == "p1axrw1llpltwa", pid("Mark Wahlberg")
    assert pid("Jack Reynor") == "p12ahaz053uqxt", pid("Jack Reynor")


if __name__ == "__main__":
    _selftest()
    if len(sys.argv) == 1:
        print("self-test OK")
    for n in sys.argv[1:]:
        print(f"{pid(n)}\t{n}")
