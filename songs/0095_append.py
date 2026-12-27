"""威風堂々 APPEND"""
from song import *
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
key = lambda c, w: (lambda a, v: a + v // 2)(*span(c, w))
# 12.125-12.875: flicks to the side with guides from one edge to the other while the other hand holds the
# wobbling middle slide: AIR lines over it, landing on the next flick's key (draft).
# 25-28.75, 38-41.5, 58-61.75: every 1/4 a hold ends (or a tap is struck) flicking to one side, a trace
# 1/64 later on the way, and the next hold's head 1/64 after that, further that way: the hand swipes
# along the floor from one hold to the next. The draft lifts it (AUL / AUR) and puts the trace on the
# floor 0.03 s later (hands.py: struck while in the air) with the FLK pointing by the side of the field.
# As 0093 67 and MarbleBlue. 25-29: no AIR, the trace a FLK the way the hand goes (critical ones too,
# not an ExTAP to strike again), the hold it slides into an ExTAP. 61.25, 61.5: the trace lies on the
# other hand's held slide and is its node (draft); the rest is the same.
swipes = 0
for t, c, w, f in sorted([(n.tick, n.cell, n.width, n.flick) for n in pjsk.notes if n.flick in ('L', 'R') and not n.trace]
                         + [(l.last, *l.points[-1][1:3], l.flick) for l in pjsk.longs if l.kind != 'GUIDE' and l.flick in ('L', 'R')]):
    way = lambda a, b: 0 < (a - b if f == 'L' else b - a) <= 3   # b lies a little that way from a
    trace = [n for n in pjsk.notes if n.trace and n.tick - t == 6 and way(c + w / 2, n.cell + n.width / 2)]
    head = [l for l in pjsk.longs if trace and l.tick - t == 12 and way(trace[0].cell + trace[0].width / 2, l.points[0][1] + l.points[0][2] / 2)]
    if not head: continue
    tr, (h, hw) = trace[0], head[0].points[0][1:3]
    e.any(t / 384, key(c, w))[4].air = ''
    try: n = e.note(tr.tick / 384, key(tr.cell, tr.width))
    except LookupError: n = None   # 61.25, 61.5: a node of the other slide
    if n: n.kind, n.flick = 'FLK', f
    e.long(head[0].tick / 384, key(h, hw)).ex = True
    swipes += 1
assert swipes == 52, swipes
# m61: the last four handovers connect full slides in just
# 58 ms. Carry each through the two side changes. The shorter
# holds earlier in the song still have separate pickups.
for m, x in ((61.75, 6), (61.5, 7), (61.25, 13), (61, 1)):
    a = e.long(m, x, end=True)
    b = e.long(m+1/32, 8 if m < 61.5 else (0 if m == 61.5 else 13))
    e.clear(m+1/64, m+1/32, ('FLK',))
    a.points.extend(b.points)
    a.air = b.air
    e.c.longs.remove(b)

# 41.53-42: the last of those holds runs on along a guide, its traces creeping left a key and a third every
# 1/16 (0.115 s): the hand is carried along, not swiping again: one SLIDE from the hold's head through
# the traces (as MarbleBlue. 41's narrow creeping traces), instead of the hold and four FLKs.
assert e.clear(41.8, 42.01, ('FLK',), keys=(0, 9)) == 4
e.drop(41.5312, 6)
# Mark the end of the stationary part and follow the guide at one speed.
e.slide((41.5312, 5, 4), *((41.75 + i/16, 5 - 1.25*i, 4, i in (0, 4)) for i in range(5)), ex=True)
# 49.375-49.833: three holds ending one after another without a judged end, each under a critical trace
# on its own keys: the end itself, not an ExTAP struck again.
for m, k in ((49.5, 13), (49.6667, 2), (49.8333, 7)): e.cut(m, k)
# 28.28, 61.28: check.py's note on a long note: the other hand's head on the keys a held slide crosses (PJSK's).
# 30.5-31.75, 34-38, 64-64.75: zigzagging and wobbling slides: an effect, kept as PJSK draws them.
# 72-76: a long slide each side that spikes out to the middle every 1/4 under a critical trace: kept.

# 5, 7, 22, 53 and 57: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((5, 8, 8), (5.75, 0, 5), (7.75, 11, 8), (22.5, 0, 4), (53.75, 0, 4), (57.5, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 6, 8 and 24: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((6.75, 0, 3), (8.75, 11, 8), (24.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 54, 55 and 56: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((54.75, 8, 8), (55.75, 8, 8), (56.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 95, 29)
