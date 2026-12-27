"""アリア MASTER"""
from song import *
from draft import path, span
e = start()

# 9-13 and 20: the gold traces are all two lanes wide. Some round to
# two keys and came out red, some to three. Keep the whole line gold.
for n in e.source.notes:
    if n.trace and n.crit and n.width > 2:
        for q in e.c.notes:
            if q.tick == n.tick and q.kind == 'TAP' and abs(q.cell - n.cell) < 1.1:
                q.kind = 'CHR'
# 9.6667 and 13.6667: these arcs start on a trace.
for m in (9+2/3, 13+2/3):
    e.long(m, 11).ex = True
# 13.1667: the run travels just three keys in 148 ms.
# Hold the initial gold trace through the two steps right.
e.carry(13+1/6, 3, (13+5/24, 4, 3), (13.25, 5, 3))
# 13.9583: the last arc flicks out left beyond the tip.
e.place(13+31/32, 1, 1, 2)
# 17.6458: the four soft traces walk right, like the gold ones at 21.
for m, x in ((17+31/48, 4), (17+19/24, 6)):
    e.note(m, x).flick = 'R'

# 29.75: two keys left in 148 ms, between taps of the other hand.
# Stay down instead of rubbing.
e.cut(29.75, 5)
e.clear(29.76, 29.84, ('FLK',))
e.slide((29.75, 5, 3), (29+19/24, 4, 3), (29+5/6, 3, 2))

# 44.9167: the fourth tap is swept left along its guide.
for m, x in ((44+23/24, 9), (45, 7)):
    e.note(m, x).flick = 'L'

# 32, 38, 40 and 49-56: each strip that swells from a new gold head is
# struck again there. The tip before it lies under that head, so they
# play as one strip. The free hand has the gold hit over it, as it has
# in 30, 34 and 36 where PJSK writes it as a note of its own.
for l in e.source.longs:
    if l.kind != 'SLD' or not (l.ex and l.head) or l.trace_head:
        continue
    if any(p.kind == 'SLD' and not p.end and p.last == l.tick for p in e.source.longs):
        e.c.notes.append(Note('CHR', l.tick, *span(*l.points[0][1:3])))
# 52.5-53: three guides join the short tapers. The right hand is down
# from 51 to 55 while the left flicks four times.
e.c.crushes.clear()
for m in (52.5, 52+2/3, 52+5/6):
    arm, = [l for l in e.c.longs if l.tick == e.t(m)]
    arm.points.append((e.t(m+1/6)-2, 11, 2, False))

# 41-43: the left hand goes up at 41 and comes down on the first trace of
# the waving guide. It stays there, breathing with it over the others.
g, = [g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(41)]
e.clear(41.5, 43.01, ('CHR',), keys=(0, 8))
wave = path(Long('SLD', [(t, x, w, True) for t, x, w, _ in g.points[2:]], ease=g.ease[2:]))
beats = [e.t(m) for m in (41.5, 42, 42.5, 43)]
e.c.longs.append(Long('SLD', [(t, x, w, t in beats) for t, x, w, _ in wave], ex=True))
e.line(41, 0, 41.5, 0)

# Lifts into a rest, down on the next key of the same hand. 9 and 11:
# around the held strip. 15: over the empty half bar. 27-31: the other
# hand opens the next phrase. From 33 on it is back within 0.3 s, so
# the ups stay plain. 43-45: up over each group of four on the right.
for m, x, end, y in ((9, 1, 9.25, 3), (11, 11, 11.25, 11), (15, 7, 15.5, 7),
                     (27, 8, 27.25, 12), (29, 9, 29+5/12, 8), (31, 9, 31.25, 9),
                     (43.5, 5, 44, 3), (44, 3, 44.5, 0), (44.5, 0, 45, 0)):
    if m not in (11, 15):
        e.kind(m, x, 'CHR')
    e.line(m, x, end, y)

# 21: carry the left slide release inwards to the next tap.
e.line(21.5, 1, 21+31/48, 4)
# 33 and 35: carry the right flicks across the gaps to the next taps.
for m, x, y in ((33, 11, 8), (35, 8, 8)):
    e.line(m, x, m+1/6, y)
# 37: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(37, 0, 37+1/6, 4)
# 51: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(51+2/3, 0, 51+11/12, 0)
save(e, 720, 29)
