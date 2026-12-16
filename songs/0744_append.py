"""CHAOS APPEND"""
from song import *
e = start()


def reshape(m, key, *points, air=None, ex=None):
    """The long note with its head at (m, key) along points (measure, cell, width[, shown]) instead of
    the path that shakes every tick; a HOLD when it no longer moves."""
    l = e.long(m, key)
    l.points = [(e.t(p[0]), p[1], p[2], p[3] if len(p) > 3 else True) for p in points]
    if len({p[1:3] for p in l.points}) == 1: l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
    if air is not None: l.air = air
    if ex is not None: l.ex = ex
    return l


def head(m, key):
    """A critical TAP that is the head of a headless long note: one ExTAP head, not a CHR on top of it."""
    e.cut(m, key); e.long(m, key).ex = True


# Critical traces that only mark the beat where long notes end (or are held through): the hand on
# them passes them in PJSK. As a CHR it would have to strike keys it still holds. Plain tails.
for m, key in ((14.25, 10), (14.75, 8), (15.75, 8), (25.4375, 2), (27.4375, 13), (43.875, 2), (44.125, 2), (44.125, 5), (53.75, 9)):
    e.cut(m, key)
# 10: the beat 5.3-10.7 lies beside the hold that starts with it (10.7-13.3); rounding made them share key 10
e.place(10, 7, 5, 5)

# 19.875-21: the glitch. Two halves that shake every tick from one critical tap, then flick out: two
# holds from the tap, a half each. 20.44-21: a middle slide and two pairs that cross back and forth
# every tick: a short hold, then both halves held from the full-width critical tap (let go 24 ticks
# before the full-width head at 20.81, PJSK does not judge those ends), and the last pair flicks out.
for key in (5, 9): e.drop(19.875, key)
e.cut(19.875, 8)
e.slide((19.875, 4, 4), (20.25, 0, 8), ex=True, air='AUL')
e.slide((19.875, 8, 4), (20.25, 8, 8), ex=True, air='AUR')
e.drop(20.4375, 8); e.hold(20.4375, 20.5625, 7, 3)
e.cut(20.625, 8)
for key in (1, 12): e.drop(20.625, key)
for key in (0, 8): e.drop(20.8125, key)
for cell, a in ((0, 'AUL'), (8, 'AUR')):
    e.hold(20.625, 20.75, cell, 8, ex=True)
    e.hold(20.8125, 21, cell, 8, air=a)

# 25-28: a full-width critical flick sideways that pulls two slides that way: the hand goes along them,
# it does not lift (no AIR). The right half of the tap is the slides' heads.
for m, cell, keys in ((25, 0, (9, 13)), (27, 8, (1, 5))):
    n = e.note(m, 8); n.air = ''; n.cell, n.width = cell, 8
    for key in keys: e.long(m, key).ex = True
# A stair of critical taps, each the head of a slide that wobbles for a moment after it: holds.
head(25.25, 13); reshape(25.25, 13, (25.25, 12, 4), (26.9375, 12, 4))
head(25.4375, 9); reshape(25.4375, 9, (25.4375, 8, 4), (25.625, 8, 4))
head(25.625, 5); reshape(25.625, 5, (25.625, 4, 4), (25.8125, 4, 4))
head(25.8125, 1); reshape(25.8125, 1, (25.8125, 0, 4), (26.75, 0, 4))
head(26.5625, 5); reshape(26.5625, 5, (26.5625, 4, 4), (26.8125, 4, 4))
# 26.75-26.94: the four ends flick right 0.1 s apart; one AIR a hand (26.81, then 27 for the right one)
head(26.625, 9); reshape(26.625, 9, (26.625, 8, 4), (26.875, 8, 4))
head(27.25, 1); l = e.long(27.25, 1); l.points = l.points[:1] + [q for q in l.points if q[0] > e.t(27.33)]
head(27.4375, 5); reshape(27.4375, 5, (27.4375, 4, 4), (27.625, 4, 4))
head(27.625, 9); reshape(27.625, 9, (27.625, 8, 4), (27.8125, 8, 4))
head(27.8125, 13); l = e.long(27.8125, 13); l.points = l.points[:1] + [q for q in l.points if q[0] > e.t(27.9)]
# 28.94: both hands hold the edges, the critical tap between them is the thumbs': the keys of the gap
e.place(28.9375, 8, 6, 4)
# 29: critical trace flicks inwards on the ends of those two slides: AIRs that way, not FLKs on the tails
for key, a in ((2, 'AUR'), (12, 'AUL')):
    e.cut(29, key); e.long(29, key, end=True).air = a
# 29.63: two slides that cross over the held ones in 0.1 s, judged nowhere: decoration on them
for key in (1, 12): e.drop(29.625, key)
head(29.8125, 2); head(29.8125, 13)
# 35-37: the trace where the slide ends is its tail; the one beside it ends the other hand's guide
for m, key in ((35.125, 9), (35.5, 5), (35.875, 9), (36.875, 7)): e.cut(m, key)

# 40.52: four slides, judged nowhere, that burst out of the middle of the full-width hold: drawn on it
for key in (6, 6, 8, 8): e.drop(40.5234, key)
e.draw((40.5234, 7.3), (40.625, 5.3), (40.7266, 3.3), color='BLK')
e.draw((40.5234, 7.3), (40.6094, 15.3), (40.625, 15.3), (40.6953, 7.3), color='BLK')
e.draw((40.5234, 8.7), (40.625, 10.7), (40.7266, 12.7), color='BLK')
e.draw((40.5234, 8.7), (40.6094, 0.7), (40.625, 0.7), (40.6953, 8.7), color='BLK')
# 40.75: the full-width critical trace flick up on the hold's end is an AIR on it
e.cut(40.75, 8); e.long(40, 8).air = 'AIR'
# 41-43: two full-width slides that swap sides every tick (41-41.5) and then grow out of the left edge
# in a sawtooth. Both hands strike the full width; the right one lifts at 41.5 with the critical
# flick in the middle; the left one holds the edge until its flick left at 42.5 (the right one strikes
# 6.7-16 at 42.375 and 42.5). The second slide then runs right under flicks up every 1/16 and ends
# with one more: a slide from 42.63 (the left hand, down again) with the FLKs on it.
for key in (0, 0): e.drop(41, key)
e.cut(41.5, 8)
e.slide((41, 0, 8), (41.5, 0, 3, False), (42.375, 0, 6, False), (42.5, 0, 7), air='AUL')
e.slide((41, 8, 8), (41.5, 7, 3), air='AIR')
e.cut(42.625, 4)
e.slide((42.625, 1, 7), (43, 8, 8), air='AIR')
# 43-44.5: slides that step or shake every tick, straightened
reshape(43, 2, (43, 0, 5), (43.0625, 8, 5), (43.25, 8, 5))
reshape(43.25, 4, (43.25, 3, 5), (43.3125, 11, 5, False), (43.375, 9, 7, False), (43.5, 5, 11))
# 43.5: a critical tap with two slides on it, judged nowhere, one smooth and one shaking the same
# way: one slide, the smooth one, let go 0.06 s early so that the hand can strike 6.7-14.7 at 43.875
# (the critical trace on its old end, 0-5.3 at 43.875, goes with it: that hand is on the next heads)
e.drop(43.5, 1); head(43.5, 1)
reshape(43.5, 1, (43.5, 0, 5), (43.5625, 3, 7, False), (43.625, 5, 8, False), (43.75, 3, 7, False), (43.8125, 1, 6))
# 43.875: two heads side by side that slide left together and lie on each other: one slide
for key in (8, 12): e.drop(43.875, key)
e.slide((43.875, 7, 8), (43.9375, 0, 8, False), (44.125, 0, 7))
reshape(44, 13, (44, 12, 4), (44.125, 12, 4))
e.cut(44.125, 9); reshape(44.125, 9, (44.125, 8, 4), (44.25, 8, 4), ex=True)
reshape(44.25, 13, (44.25, 11, 5), (44.375, 11, 5))
reshape(44.375, 9, (44.375, 7, 5), (44.5, 7, 5))
# 45-48.5: the same. 45: it flashes every tick between 0-13.3 and a narrow block that runs right
# and back; the hold keeps to the left edge, inside the wide flash (compare.py: held 75%).
head(45, 2); reshape(45, 2, (45, 0, 5), (45.25, 0, 8))
head(45.25, 13); reshape(45.25, 13, (45.25, 11, 5), (45.5, 0, 9, False), (45.75, 0, 3))
# 46.5: it shrinks to the right in a sawtooth beside the other hand's taps: its steps
head(46.5, 10)
reshape(46.5, 10, (46.5, 7, 9), (46.625, 8, 8, False), (46.6875, 9, 7, False), (46.75, 9, 7, False), (46.8125, 11, 5, False),
        (46.875, 11, 5, False), (46.9375, 12, 4, False), (47, 12, 4))
# 47: one slide that forks into two at 47.25 and both flick up at 47.5: the second one's head for the right hand
reshape(47, 2, (47, 0, 9), (47.125, 0, 3, False), (47.3125, 0, 4, False), (47.5, 0, 8))
reshape(47.25, 8, (47.25, 12, 4), (47.5, 8, 8), ex=False)
# 47.875: two slides that shake into the middle and back every 1/64: their outer edges, kept apart
head(47.875, 2); head(47.875, 13)
reshape(47.875, 2, (47.875, 0, 5), (48, 4, 4, False), (48.125, 5, 3, False), (48.25, 4, 4, False), (48.375, 3, 5, False), (48.5, 0, 7))
reshape(47.875, 13, (47.875, 11, 5), (48, 8, 4, False), (48.125, 8, 3, False), (48.25, 8, 4, False), (48.375, 8, 5, False), (48.5, 9, 7))

# 49: two edge slides that shake their width every tick: holds
reshape(49.0469, 1, (49.0469, 0, 4), (49.25, 0, 4))
reshape(49.1719, 13, (49.1719, 12, 4), (49.375, 12, 4))
# 49.5-50.375: full-width critical traces that slow down from 1/32 to 1/8 under a rain of guides. A rub
# over the whole field: FLKs from side to side, the 1/32 at 1/16 (draft.py made the middle an AIR
# line and left two out). The rain is not drawn over it: keys under every drop.
e.clear(49.52, 50.01, ('FLK', 'CHR'))
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(49.9167)]
e.c.crushes = [z for z in e.c.crushes if not e.t(49.5) <= z.tick < e.t(50.4)]
for i, m in enumerate((49.5625, 49.625, 49.6875, 49.75, 49.7917, 49.8333, 49.875, 49.9167, 49.9583, 50)):
    e.add('FLK', m, 0 if i % 2 == 0 else 8, 8)
# 50.5-50.75: three full-width trace flicks up, 0.2 s apart: half the field each, by turns
for m in (50.5, 50.625, 50.75): e.cut(m, 8)
for m, kind, cell in ((50.5, 'CHR', 0), (50.625, 'TAP', 8), (50.75, 'TAP', 0)): e.add(kind, m, cell, 8, air='AIR')
# 50.875, 51.875: three slides side by side, two of them swapping places every tick: three holds
# (one hand has the two that lie together, 8 keys), the swapping ones as long as either is there
for key in (4, 8, 12): e.drop(50.875, key)
e.drop(51.25, 5)
e.cut(50.875, 5); e.cut(50.875, 13)
e.hold(50.875, 51.375, 4, 4, ex=True); e.hold(50.875, 51.25, 8, 4); e.hold(50.875, 51.125, 12, 4, ex=True)
for key in (0, 4, 8): e.drop(51.875, key)
e.drop(52.25, 9)
e.cut(51.875, 1); e.cut(51.875, 9)
e.hold(51.875, 52.125, 0, 4, ex=True); e.hold(51.875, 52.25, 4, 4); e.hold(51.875, 52.375, 8, 4, ex=True)

# 53: a slide that shakes wider until the full-width tap; let go just before it (PJSK judges no end)
# 53.875-54.25: the two sweeps right are FLKs 0.025 s apart; draft.py halves their tails (12-16 twice).
head(53, 6); reshape(53, 6, (53, 5, 3), (53.1875, 2, 9))
# 53.25-53.5: a full-width critical tap, then traces that close in to keys 8-10.7 and open out again,
# 0.016 s apart, and a full-width flick up: every one of them covers 8-10.7, PJSK's hand stays there.
# One slide of that shape from the tap; its hand lifts at 53.5 while the other starts the next slide.
e.cut(53.25, 8); e.clear(53.26, 53.49, ('FLK',))
e.slide((53.25, 0, 16), (53.3281, 8, 3, False), (53.4219, 8, 3, False), (53.5, 8, 8), ex=True, air='AIR')
reshape(53.5, 1, (53.5, 0, 5), (53.625, 0, 4))
for key in (5, 9): e.cut(53.625, key)
reshape(53.625, 5, (53.625, 4, 4), (53.75, 4, 4), ex=False)
reshape(53.625, 9, (53.625, 8, 4), (53.75, 8, 4), ex=True)
reshape(53.75, 13, (53.75, 12, 4), (53.875, 11, 5))
# 54.875-55.5: a slide that shakes over to the right edge and another one that starts on it and
# shakes at the left edge; both flick up together. Their edges; the middle key at 55.375 is the thumbs'.
head(54.875, 12)
reshape(54.875, 12, (54.875, 8, 8), (54.9375, 12, 4, False), (55.375, 12, 4, False), (55.5, 8, 8))
reshape(55.125, 8, (55.125, 0, 5), (55.375, 0, 4, False), (55.5, 0, 8), ex=False)

# 60.5: two halves that swap every tick and cross over just before they flick out: two holds
head(60.5, 12)
reshape(60.5, 2, (60.5, 0, 8), (61, 0, 8)); reshape(60.5, 12, (60.5, 8, 8), (61, 8, 8))
# 68.5: a slide that shakes down to the middle and opens out again to the full-width flick up
head(68.5, 8); reshape(68.5, 8, (68.5, 4, 8), (68.6875, 7, 2, False), (68.8125, 7, 2, False), (69, 0, 16))
# 76.5: one critical tap and two slides from it that part to the edges: a key each, the two heads
e.cut(76.5, 8)
for key in (8, 8): e.drop(76.5, key)
e.slide((76.5, 7, 1), (77, 0, 3), ex=True, air='AIR')
e.slide((76.5, 8, 1), (77, 13, 3), ex=True, air='AIR')
save(e, 744, 35)
