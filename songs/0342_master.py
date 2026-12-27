"""Blue Star MASTER"""
from song import *
e = start()
# 1, 27 and 29: keep both raised arms distinct above the
# full-width landing, including the two curves that exchange sides.
for m in (1.75, 27.5, 29.5):
    for x in (0, 8):
        e.line(m, x, m+.25, x)
# 6: from both outer tips, land left then move the pair right.
e.line(6, 0, 6.25, 0)
e.line(6, 13, 6.25, 7)
e.kind(6.9375, 5, 'CHR')
e.line(6.9375, 0, 7.125, 5)
e.line(6.9375, 5, 7.125, 11)

# 42: rise from the widening arms after the central figure.
# 68: the last single broad curve rises straight up.
e.line(42.75, 0, 43, 0)
e.line(42.75, 8, 43, 11)
e.line(68.75, 0, 69, 0)

# 17 and 23: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((17.75, 0, 0), (17.75, 8, 7), (23.75, 0, 0), (23.75, 8, 13)):
    e.line(m, x, m+0.25, y)
save(e, 342, 29)
