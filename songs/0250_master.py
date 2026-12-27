"""腐れ外道とチョコレゐト MASTER"""
from song import *
from draft import edge
e = start()
# PJSK's MASTER has no traces and no guides. What it draws with judged long notes (the arcs, the X and
# the S curves, the two letters at 41.75, the stairs of slides at 132-135 with keys on both sides, the
# rain of short holds at 84-99) is held as it is, and so is what shakes, flickers, wobbles or jags (0.5,
# 3.75, 11.75, 27 the lens and its crack, 34, 35, 37.5, 40, 43, 55.375, 72.5, 103.375, 140): effects.
# 62.5 and 111: both slides meet on the centre keys and part again.
# Keep the shared middle and every wobble. The two distinct heads and
# the split tails survive a round trip even where the hands meet.
# 83.25 and 99: six one-lane critical hits walk along the edge of a
# moving slide. Follow the actual lane boundaries. At 83.875 leave
# key 14 for the hold immediately after the stair.
for m, lanes in ((83.25, range(5, 11)), (99, range(11, 5, -1))):
    for i, lane in enumerate(lanes):
        t = m + i / 8
        left, right = edge(lane * 4 / 3), edge((lane + 1) * 4 / 3)
        n, = [n for n in e.c.notes if n.tick == e.t(t)]
        n.cell, n.width = left, (14 if t == 83.875 else right) - left
# AIRs the draft took off because it splits hands at key 8 (a key across the middle):
# 12: the right hand flicks 4-16 out while the left one lets go of its slide; the full-width flick at
# 12.25 is the left hand's. 17.75: 4-12 is the left hand's (the right one ends its slide on 12-16 then),
# and its next is the slide head at 18.
e.air(12, 10, 'AUR'); e.air(17.75, 8, 'AUL')
# 42.875-43.125: the flicks at 42.875 (0-8) and 43.125 (4-12) are both the left hand's (the right one
# ends its slide on 12-16 at 43.125), 0.23 s apart: only the last; the right hand's next is at 43.375.
e.air(42.875, 4, ''); e.air(43.125, 8, 'AIR')
# 116-119: each double has one up flick, left for six beats, then
# right for six. The other hand plays the full-width singles between
# them. A beat at 260 BPM (231 ms) is enough for each lift, as in the
# ULTIMA doubles at 136-139. Keep the two full-width lifts as well.
for i in range(6):
    e.air(116 + i / 4, 1)
    e.air(118 + i / 4, 14)
# 120-121: the doubles travel inwards and out again. The up flick
# stays on the left of the pair for four beats, then on the right.
for i, key in enumerate((1, 6, 6, 1, 14, 9, 9, 14)):
    e.air(120 + i / 4, key)

# 23: open out from the paired slide releases to the next chord.
e.line(23.5, 5, 24, 0)
e.line(23.5, 8, 24, 12)

# 30.75 and 46.75: mirror the outer up at the second short hold. Its
# hand has a full beat before the moving doubles. Keep the close hold
# tips down.
e.air(30.75, 0)
e.air(46.75, 12)
save(e, 250, 36)
