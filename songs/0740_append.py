"""羽歌 APPEND"""
from song import *
e = start()
# 16-17: the held slide opens into a zigzag over the whole field while the scroll speeds up and leaps:
# an effect, kept as PJSK draws it.
# 33.5-34: a plain tap with a guide that goes over to the left edge and back in half a bar, a trace on it
# every 1/16: the hand is carried along the floor over the traces, not lifted (it starts on a plain tap).
# The draft made an AIR line of it, which drops the six traces between: a SLIDE along the guide instead,
# from the tap to the last trace on its end.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(33.5)]
e.cut(33.5, 13); e.cut(34, 13)
e.slide((33.5, 11, 5), (33.75, 0, 5, False), (34, 11, 5))
# 37.875-38: three slides let go one after another to the right, with a trace on the slide still held
# between each two: steps of the slides (the draft has the second as one), not a FLK.
e.cut(37.9062, 5)
# 45.4, 46.4: a tap and traces moving onto the other hand's slide, left (45) and right (46): the FLKs go
# the way the hand moves.
for m in (45.4062, 45.4375): e.note(m, 10, ('FLK',)).flick = 'L'
for m in (46.4062, 46.4375): e.note(m, 5, ('FLK',)).flick = 'R'
# 55-55.78: a critical tap and a critical trace 1/96 apart lead the hand onto the head of a slide 1/96
# later, each beat the other way: the hand slides in, so the heads are ExTAPs.
for m, key in ((55.0312, 8), (55.2812, 7), (55.5312, 8), (55.7812, 7)): e.long(m, key).ex = True
# 60: four critical slides fan out from the middle; three of them have no head in PJSK and start under
# the one that has: ExTAPs, struck with it.
for l in e.c.longs:
    if e.t(60) <= l.tick <= e.t(60) + 1 and l.kind == 'SLD': l.ex = True

# 72: alternate the flicks over the rests, starting on the left.
for m, x, y in ((72.25, 0, 3), (72.5, 9, 8)):
    e.line(m, x, m+0.25, y)
save(e, 740, 30)
