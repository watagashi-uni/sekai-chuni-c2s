"""今はいいんだよ。 MASTER"""
from song import *
e = start()
e.ground()
e.flow()
K = 1/384


def into(m, key, cell, w):
    """The hand on (m, key) is on the head of the unjudged strip 1/64 later:
    one touch. Start the strip there, with the first trace as its gold head."""
    e.carry(m, key, (m + 6*K, cell, w)).ex = True


# m8.75-11.25. A critical trace brushes outwards into the trace a curve starts
# from. m16-23: the same from a tap, inwards. One hand, one touch each.
for m, key, cell, w in ((8.75, 4, 3, 2), (9.75, 8, 11, 2), (10.75, 8, 11, 2), (11, 4, 3, 2), (11.25, 8, 11, 2)):
    into(m, key, cell, w)
for m in (16.25, 16.75, 17.25, 20.25, 21.25, 22.75): into(m, 0, 3, 4)
for m in (18.25, 18.75, 19.25, 20.75, 22.25, 23.25): into(m, 12, 9, 4)

# m15.5. Both hands strike, run out to the edges and stay down there while
# the strips close. The draft struck the strips again 1/96 later.
for x, edge, tip in ((3, 0, 0), (9, 12, 14)):
    e.drop(15.5 + 4*K, edge + 1)
    e.cut(15.5, x)
    e.slide((15.5, x, 4), (15.5 + 8*K, edge, 4), (15.75, tip, 2), ex=True)

# m27.75. The two guides after the strips only fade away.
e.c.crushes = [z for z in e.c.crushes if not e.t(27.7) < z.tick < e.t(28)]

# m28.25. Three strips over each other close in from the full width and open
# again under two taps. Each hand has its half, in and out, and lifts with the
# upward traces on the last beat. The two inner strips are the same movement.
wide = e.long(28.25, 0)
for l in [l for l in e.c.longs if e.t(28.25) <= l.tick <= e.t(28.25) + 2]: e.c.longs.remove(l)
e.clear(28.25, 28.26)
e.clear(28.48, 28.51)
for side in (0, 1):
    e.c.longs.append(Long('SLD', [(t, x + side*w/2, w/2, show) for t, x, w, show in wide.points], ex=not side, air='AIR'))

# m28.75-36. One hand strikes the edge, runs in over two traces 1/128 apart
# and swings back out with a flick. PJSK draws one strip the first time, then
# two, then three, each starting further along and ending further out. All of
# them leave the one gold head. The last trace is a flick out of the tail, or
# with three strips the outermost tail itself lifts.
for m, side in ((28.75, 0), (29.25, 0), (29.75, 0), (30.75, 1), (31.25, 1), (31.75, 1),
                (32.75, 0), (33.25, 1), (33.75, 0), (34.75, 1), (35.25, 0), (35.75, 1)):
    t, x = e.t(m), 12 if side else 0
    arms = [l for l in e.c.longs if l.kind == 'SLD' and t <= l.tick <= t + 6]
    for l in arms:
        if l.points[0][:3] != (t, x, 4):
            l.points = [(t, x, 4, True)] + [(k, a, w, show and k == l.last) for k, a, w, show in l.points if k > t + 2]
        l.ex = True
    e.clear(m, m + .01, keys=(x, x + 4))
    e.clear(m + .23, m + .249)
    if len(arms) == 3:
        e.cut(m + .25, 1 if not side else 15)
        e.long(m + .25, 1 if not side else 15, end=True).air = 'AUR' if side else 'AUL'
# m32.5, 34.5. The full-width upward trace a tick after the double lift is that lift.
for m in (32.5, 34.5): e.cut(m + K, 8)

# m36.48, 37.55. Two-key critical traces inside a brush to the right.
e.kind(36.5 + 4*K, 11, 'FLK')
e.flick(36.5 + 4*K, 11, 'R')
# m37.55. Both hands glide right over the last traces into the closing strips.
a = 14418*K
for key, *way in ((0, (4, 3), (5, 3), (7, 2)), (7, (11, 2), (12, 3), (13, 3))):
    e.carry(a, key, *((k*K, *s) for k, s in zip((14436, 14442, 14450), way))).ex = True

# m16-22, 28.5-34.5. The double lifts at the head of each phrase: both hands
# stay up to their own next key, one an eighth later, the other a sixteenth
# after that. m20 and 22: the other hand has a tap, only one goes up.
for m, first, y, z in ((16, 8, 8, 4), (18, 0, 4, 8), (28.5, 0, 0, 7), (30.5, 8, 8, 5), (32.5, 0, 3, 8), (34.5, 8, 8, 4)):
    e.line(m, first, m + 1/8, y)
    e.line(m, 8 - first, m + 3/16, z)
e.line(20, 0, 20.125, 4)
e.line(22, 12, 22.125, 8)
save(e, 822, 26)
