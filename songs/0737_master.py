"""導火愛 MASTER"""
from song import *
e = start()
# 1-3 and 6: a single quick trace beside a tap is a short flick.
# Keep the opening taps, including the simultaneous opposite strikes.
for m, x, way in ((1+1/3, 4, 'L'), (2+1/3, 10, 'R'), (3+1/3, 5, 'L'),
                  (3+5/6, 8, 'R'), (6+5/6, 8, 'R')):
    e.swipe(m, x, way, head='TAP')

# 4: the repeated paired ups are 175 ms apart, with both hands free.
e.air(4.75, 1, 'AUL')
e.air(4.75, 10, 'AUR')

# 6, 29: the small taps lead straight into the trace-headed bows.
# Follow the short guides instead of tapping a second head.
for m, key, x, gap in ((6, 14, 11, 16), (6+11/24, 7, 5, 4), (29, 8, 11, 16)):
    n = e.note(m, key)
    l = e.long(m + gap/384, x)
    e.clear(m, m + gap/384, ('FLK',))
    e.cut(m, key)
    l.points.insert(0, (n.tick, n.cell, n.width, True))

# 13-16: the six little four-tick departures from taps were missing.
# Both hands come inward on the paired slide releases at 16.25.
for m, x, way in ((13.25, 0, 'L'), (13.75, 0, 'L'), (14.25, 12, 'R'),
                  (14.75, 12, 'R'), (15.25, 3, 'L'), (15.75, 9, 'R')):
    e.add('FLK', m + 4/384, x, 4, flick=way)
e.note(16.25 + 4/384, 4).flick = 'R'
e.note(16.25 + 4/384, 10).flick = 'L'

# 16.75: the gold right tap crosses the field along a straight guide
# to the left trace head at 17. Hold through the return to the middle.
e.c.lines.clear()
e.cut(16.75, 14)
l = e.long(17, 1)
l.ex = True
l.points[:0] = [(e.t(16.75), 13, 3, True), (e.t(16) + 317, 9, 3, True),
                (e.t(16) + 355, 4, 3, True)]

# 18, 46, 51: one centre key opens into paired lifts. Give each
# arm its half of the original attack and keep the widening paths.
for m, w in ((18, 3), (46, 3), (51, 4)):
    e.cut(m, 8)
    for l in e.c.longs:
        if l.tick == e.t(m):
            x = 8-w if l.points[-1][1] == 0 else 8
            l.points[:1] = [(l.tick, x, w, True), (l.tick + 2, 8-w, 2*w, False)]

# 19: the right guide goes in and stops before the outward up.
# A flick in the centre would require scrubbing against that motion.
e.cut(19, 13)
e.cut(19.125, 7)
e.slide((19, 12, 4), (19+1/24, 5, 6), (19.125, 5, 6), ex=True, air='AUR')

# 31: the rapid one-key tremolo is a continuation between two
# slides. Follow every reversal, keeping the two left taps separate.
e.clear(31.6, 31.875, ('FLK',))
l = e.long(31 + 11/24, 13)
next_arm = e.long(31.875, 8)
l.points.extend((e.t(31.625) + i*16, 7 if i%2 else 8, 2 if i%2 else 3, True)
                for i in range(6))
l.points.extend(next_arm.points)
e.c.longs.remove(next_arm)

# 4, 45: the sweeping and slowing tips catch the following strikes
# early. At 4.583 the first trace still overlaps the attack; take
# both neighbouring traces with one outward flick clear of key 7.
for m, key in ((4 + 5/24, 9), (4.25, 7), (4 + 7/12, 5), (45.375, 7)):
    e.kind(m, key, 'CHR')
e.clear(4 + 7/12, 4.625 + 1/384, ('FLK',))
e.add('FLK', 4 + 236/384, 1, 3, flick='L')

# 9: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(9, 0, 9+5/24, 4)
# 16-25: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((16.625, 3, 0), (16.625, 9, 13), (18.125, 0, 3), (18.125, 12, 9), (22.625, 0, 0),
                (22.625, 12, 12), (25.125, 0, 3), (25.125, 12, 9)):
    e.line(m, x, m+0.125, y)
# 23: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((23.125, 0), (23.625, 12)):
    e.line(m, x, m+0.125, x)
# 27 and 55: sustain the flicks over the long notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((27, 0, 0), (27.5, 11, 12), (55+1/12, 11, 11)):
    e.line(m, x, m+0.125, y)
# 27: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((27.125, 12), (27.625, 0)):
    e.line(m, x, m+0.125, x)
# 45, 50 and 54: hold both lifts up to the next chord.
for m, x, y in ((45, 3, 0), (45, 8, 12), (50.125, 0, 0), (50.125, 11, 11), (54.125, 0, 0),
                (54.125, 8, 12)):
    e.line(m, x, m+0.125, y)
save(e, 737, 30)
