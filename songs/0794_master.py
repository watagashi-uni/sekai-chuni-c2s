"""デロスサントス MASTER"""
from song import *
from draft import drawing
e = start()

# 2.625: an ordinary tap pulls a guide in over three traces 0.1 s apart,
# like the short slides around it. The draft made an AIR line of it.
e.c.lines.clear()
e.cut(2.625, 13); e.cut(2.75, 9)
e.slide((2.625, 13, 3), (2+43/64, 12, 3, True), (2+23/32, 11, 3, True), (2.75, 9, 3))

# 6.77: the left hand flicks off the bar the right one has just slid
# into. The keys of the bar are not the left hand's.
e.place(6+37/48, 1, 1, 6)

# 18.6, 19.4 and 25.6: the second diagonal is the other hand's: the first
# hand has a tap in the middle right after, where it stopped. End the
# first a cell short, or the two become one strip across the field.
for m, x, cell in ((18.625, 8, 9), (19.375, 4, 4), (25.625, 8, 9)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (arm.last, cell, 3, True)

# 19.64-19.7: a face with a hat. Its ears have no head in PJSK; with the
# mouth and the eyes they are only drawn.
for x, a, b, c, d in ((2, 2.8, 1.5, 4, 4), (13, 14.6, 15.8, 13.4, 13.4)):
    e.drop(19+123/192, x)
    e.draw((19+123/192, a), (19+267/384, b), color='BLK')
    e.draw((19+267/384, c), (19+123/192, d), color='BLK')
    e.draw((19+123/192, a), (19+123/192, d), color='BLK')
for x in (6, 11.3):
    e.draw((19+129/192, x-1.7), (19+132/192, x), (19+129/192, x+1.7), color='BLK')

# 37-52: a trace on the end of a long note is that end. The flicked ones
# lift the hand, the plain ones only leave.
for n in [n for n in e.c.notes if n.kind == 'FLK' and n.tick >= e.t(37)]:
    x = n.cell + n.width / 2
    e.c.notes.remove(n)
    if n.tick >= e.t(44): e.long(n.tick / 384, x, end=True).air = 'AIR'

# 50.5-50.9: the brackets around the word came out as two dots each.
e.c.crushes = [z for z in e.c.crushes if not any(e.t(50.5)+a <= z.tick <= e.t(50.5)+a+6 for a in (12, 124))]
for a, b in ((18, 12), (124, 130)):
    c = (a + b) / 2
    e.draw(*((50.5 + t/384, x) for t, x in ((a, .7), (c, 1.5), (b, 3.3), (b, 6), (c, 7.9), (a, 8.7))), color='BLK')

# 52.1-52.25: the upper letters of the last word were taken for flashes.
e.c.crushes += drawing([l for l in e.source.longs if e.t(52)+30 < l.tick < e.t(52.25) and not l.head and not l.end],
                       seconds=e.c.seconds(48) / 48)

# 54.7: the title passes at five times the speed before the stop, 55.3: a
# picture the same way. Both are only seen.
at = lambda m, *way: e.draw(*((m + t/384, x * 4/3) for t, x in way), color='BLK')
title = lambda *way: at(54.5, *way)
for t in (62, 69):                                          # the last letter of either line
    title((t+5, 9.4), (t+5, 11.6), (t, 9.5)); title((t+2, 10.6), (t, 11.5))
title((66, .3), (66, 5.6)); title((68, 1.5), (65, 1.5)); title((68, 3.5), (65, 3.5), (62, 2.5))
title((67, 6.5), (65, 6.5), (62, 4.5))
title((68, 7.5), (62, 7.5)); title((66, 7.5), (64, 8.6))
title((75, 1.2), (75, 2.9)); title((73, .3), (73, 3.8)); title((73, 2.5), (69, 1.5))
title((75, 3.5), (74, 4.5)); title((74, 3.5), (73, 4.5))
title((69, 5.5), (75, 5.5)); title((69, 7.5), (75, 7.5)); title((75, 5.5), (75, 7.5)); title((69, 5.5), (69, 7.5))

face = lambda *way: e.draw(*((55.25 + (t-288)/384, x * 4/3) for t, x in way), color='YEL')
face((304, 4.5), (303, 5.5), (302, 6), (301, 4.5)); face((302, 7.5), (301, 9), (299, 9), (297, 7.5))
face((301, .5), (299, 1.5), (297, 2)); face((300, 2.5), (300, 7.5)); face((298, 4.3), (298, 6.7))
face((297, 3.5), (296, 2.6), (296, 8)); face((295, 4.5), (292, 3.5), (291, 2.5))
face((295, 5.5), (292, 7), (291, 8)); face((294, 1.5), (293, .5), (292, 1), (291, 1.5), (291, 2.5))
face((300, 10.5), (298, 11.3), (296, 11.6), (292, 11.5), (291, 10), (291, 8))

# 46-52: one hand holds a word, the other flicks and strikes the same
# edge an eighth later, by turns. That hand stays in the air between.
for m in (46, 46.25, 48, 48.25, 51, 51.25, 51.5, 51.75, 52):
    x = 14 if m in (46, 48.25, 51.25, 51.75) else 2
    if m in (46, 48, 51): e.kind(m, x, 'CHR')
    e.line(m, x, m + .125, x)

# 5-9 and 20-25: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((5, 0, 0), (9, 11, 12), (20.5, 11, 9), (21, 0, 3), (25, 11, 9)):
    e.line(m, x, m+0.125, y)
# 20, 24 and 26: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((20, 0, 4), (24, 0, 3), (26, 0, 4)):
    e.line(m, x, m+0.125, y)
# 29: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(29, 0, 29.125)
e.line(29, 11, 29.125, 8)
save(e, 794, 29)
