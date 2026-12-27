"""Journey APPEND"""
from song import *
e = start()
# 5.75, 7.25, 9.75, 79.75, 83.75 and the answers to them: a critical trace beside the note that was
# just struck, 0.03 s after it, along a guide: the hand swipes outwards, it does not strike twice
for m, key, way in ((5.765625, 14, 'R'), (5.890625, 1, 'L'), (7.265625, 2, 'L'), (9.765625, 1, 'L'), (9.890625, 14, 'R'),
                    (79.765625, 14, 'R'), (79.890625, 1, 'L'), (83.765625, 1, 'L'), (83.890625, 14, 'R')):
    n = e.note(m, key); n.kind, n.flick = 'FLK', way
# 24, 67 (two broad slides that change sides four times in 0.23 s), 39-40.9 (the inner edge of the right
# slide shakes every 6 ticks), 53.5 (one that shakes up to the whole field and back): effects, kept.
# 57.5, 58: the arm comes over from its AIR line, strikes and sweeps back along the floor to where the
# next line starts: no AIR off the first note of that
e.air(57.5, 14, ''); e.air(58, 12, '')
# 86.7: the guide only leads the hand back over the last two traces: not drawn
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(86.6)]

# 11: each pair sends one hand in from the edge. At 23/27
# and 66/70 the other hand lifts out. At 86 the two strokes
# alternate twice as fast, then the right release goes left.
for m in (11, 23, 27, 66, 70, 86):
    e.flow(m, m+.75)

# 3 and 85: four short brushes leave the inner gold key in
# each phrase. The trace half way out moves with the hand.
for i in range(4):
    e.flick(3+i/8+1/64, 3, 'L')
    e.flick(85+i/8+1/64, 11, 'R')

# 1 and 60: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1, 0, 4), (60.5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 22 and 26: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((22.125, 8, 8), (22.375, 1, 4), (26.125, 3, 4), (26.375, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 35: keep the left hand up from the flick to the next hold while the
# right plays the run.
e.line(35, 0, 35.25, 4)
# 45: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(45.75, 8, 45.875, 11)
# 46: open out from the paired lifts to the next chord.
e.line(46, 4, 46.125, 0)
e.line(46, 8, 46.125, 12)
save(e, 235, 32)
