"""乙女解剖 MASTER"""
from song import *
e = start()
# 19.75 and 27.75: a pair flicked outwards closes the phrase, with
# a beat of rest before the same alternating figure starts again.
# Both hands stay up until its first two keys.
for m, a, b, right in ((19.75, 5, 10, 13), (27.75, 5, 10, 12)):
    for x, y in ((a, 2), (b, right)):
        e.kind(m, x, 'CHR')
        e.line(m, x, m + .25, y)
save(e, 92, 28)
