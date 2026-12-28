"""six papers, six days: how long, how many pages, where he stops. used by read_pages.py (blender) and read.py (picture)"""
import os
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#        paper        pages len stop   from..to(turns)          hold ends   how long one page takes
SHOT = dict(jan=("hc", 37, 46, 22, 10, 21.5, 34, 9.), feb=("mhc", 19, 34, 14, 9, 18, 27, 9.), mar=("maxrl", 60, 66, 11, 9, 17, 29, 9.), apr=("composer2", 23, 35, 9, 9, 16, 26, 9.), may1=("dppo", 29, 40, 27, 9, 23, 34, 8.), may2=("polar", 17, 33, 5, 9, 15.5, 25, 10.))
ORDER = list(SHOT)
def turns(k):  # when every page leaves the thumb. slow, faster, faster, a stop, and off again
    n, N, L, st, a, b, c, D = SHOT[k]; m = st - 1; o = [a + (b - a) * (i / m) ** .72 for i in range(m)]; r = N - st; rate = max((L + 1 - c) / r, .45) if k != "may1" else 2.6; return o + [c + rate * r * (i / r) ** .8 for i in range(r)], D
def tex(n, p):  # the real page. a page with a mail address on it is replaced by its neighbour
    if p == 1: return f"{A}/s2/read/tex_{n}.png" if n in ("maxrl", "dppo") else f"{A}/title/tex/{n}.png"  # these two without the date of a later version
    for d in (0, 1, -1, 2, -2, 3, -3, 4, 5, 6, 7, 8, 10, 12):
        f = f"{A}/title/pages/{n}_{p + d:02d}.png"
        if os.path.exists(f): return f
    return f"{A}/title/pages/{n}_{12 + p % 9:02d}.png" if os.path.exists(f"{A}/title/pages/{n}_{12 + p % 9:02d}.png") else f"{A}/title/pages/{n}_31.png"
