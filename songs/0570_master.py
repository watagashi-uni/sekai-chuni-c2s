"""スター MASTER"""
from song import *
e = start()
# 2, 43 and 51: the two arms branch from a single played
# attack. Give each finger its own half, then fan out along
# the actual contours. The zero-length hold at 2 is that head.
e.cut(2, 5)
for arm in e.c.longs:
    if arm.tick in {e.t(2), e.t(43.5), e.t(51.5)}:
        x = 5 if arm.points[-1][1] == 0 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+4, *arm.at(arm.tick+4), False)]
        arm.ex = arm.tick != e.t(2)

# 8 and 10: guard the repeat just beyond each moving tip.
e.kind(8.6875, 7, 'CHR')
e.kind(10.6875, 4, 'CHR')

# 11-13: the right hand goes up then returns for small
# guided shifts alongside the left jack. Keep each attack
# and carry the last pair of pulses into the trace head.
e.kind(11.6875, 8, 'CHR')
e.clear(12, 13, keys=(7, 16))
for m, x, y in ((12.125, 12, 11), (12.375, 7, 8), (12.625, 12, 11)):
    e.glide(4, (m, x), (m+.0625, y), (m+.125, 9), ex=m == 12.125)
e.line(11.6875, 8, 12.125, 12)
e.long(13, 9).points[:0] = [(e.t(12.875), 7, 4, True), (e.t(12.9375), 8, 4, True)]

# 20-27: retain the quick outward flicks. At 23 the left
# one starts on a held tip, so lift there in its direction.
e.cut(23.75+1/96, 0)
e.long(23.5, 0).air = 'AUL'

# 28-31: both hands lift at the ends of the crossing pattern
# and fall on the next chord.
for m, x, y, head in ((28, 0, 5, 5), (29, 0, 5, 7), (30, 7, 12, 0)):
    e.long(m+1, head).ex = True
    e.line(m+.75, x, m+1, head if m != 29 else 0)
    e.line(m+.75, y, m+1, 7 if m == 29 else 10)

# 31 and 33: each diagonal is one uninterrupted pass.
# Keep the beat taps outside the guides and show the pulses.
e.drop(33, 0)
e.drop(33.25, 3)
for m, xs in ((31.5, (0, 3, 6, 10, 13)), (31.75, (0, 3, 6, 10, 13)),
              (33, (0, 3, 5, 8, 11)), (33.25, (3, 5, 8, 11, 13))):
    for i, x in enumerate(xs):
        if m < 33 or i > 1:
            e.cut(m+i/16, x+1)
    e.glide(3, *((m+i/16, x) for i, x in enumerate(xs)), ex=True)

# 37: hold both real ups for the long break.
e.kind(37, 0, 'CHR')
for x, y in ((0, 4), (8, 8)):
    e.line(37, x, 37.875, y)

# 45-46: return the lifted hand onto its broad swoop,
# with one reversal and the original flick at release.
e.kind(45.5, 7, 'CHR')
e.clear(45.75, 46.01, keys=(4, 16))
e.glide(8, (45.75, 8), (45.8125, 4), (45.875, 1),
        (45.9375, 4), (46, 8), ex=True, air='AUR')
e.line(45.5, 7, 45.75, 8)

# 53 and 56-60: the wide beats over the joins are real
# taps. Show where the free hand can land alongside the
# travelling hand without cutting any of the curves.
for m, x, y, w in ((53.5, 4, 3, 2), (56.6875, 5, 9, 2),
                    (58.6875, 3, 4, 3), (60.6875, 0, 11, 5)):
    e.place(m, x, y, w)

# 55: overlap the fast left pair by one extra panel to
# keep the first hit under a narrow, early sweep.
e.place(55.25+1/96, 3, 2, 5)

# 8-10 and 20-24: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((8, 8, 8), (10, 0, 4), (20, 12, 8), (24, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 16 and 17: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((16.5, 12), (17.5, 0)):
    e.line(m, x, m+0.25, x)

# 8-10: four left strokes, then two on the right. Each finishes
# three keys beyond the tap. Keep the opposite taps quite separate.
for m in (8.25, 8.75, 9.25, 9.75, 10.25, 10.75):
    e.add('FLK', m + 1/96, 0 if m < 10 else 12, 4, flick='L' if m < 10 else 'R')
save(e, 570, 29)
