"""妄想感傷代償連盟 APPEND"""
from song import *
e = start()
# 31.625 and 32.625: the two zigzag strips exchange sides every
# few ticks. Keep both shapes, with the opposite hand on the taps.
# 59-61 and 61-62.9375: the outer finger rests on a straight guide
# through twelve and eleven plain traces respectively. Keep their
# uneven rhythm as visible slide nodes instead of requiring repeated
# rubs on stationary keys. Leave the opposite critical traces alone.
for start, end, key, count in ((59, 61, 0, 12), (61, 62.9375, 13, 11)):
    ticks = sorted(n.tick for n in e.c.notes if e.t(start) < n.tick <= e.t(end)
                   and n.kind == 'FLK' and n.cell == key)
    assert len(ticks) == count and ticks[-1] == e.t(end)
    e.cut(start, key)
    for t in ticks:
        e.cut(t/384, key)
    e.slide((start, key, 3), *((t/384, key, 3) for t in ticks))

# 11: open out from the paired flicks to the next chord.
e.line(11.25, 4, 11.375, 0)
e.line(11.25, 8, 11.375, 12)
save(e, 194, 26)
