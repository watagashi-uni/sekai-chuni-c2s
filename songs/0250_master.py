"""腐れ外道とチョコレゐト MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides. What it draws with judged long notes (the arcs, the X and
# the S curves, the two letters at 41.75, the stairs of slides at 132-135 with keys on both sides, the
# rain of short holds at 84-99) is held as it is, and so is what shakes, flickers, wobbles or jags (0.5,
# 3.75, 11.75, 27 the lens and its crack, 34, 35, 37.5, 40, 43, 55.375, 72.5, 103.375, 140): effects.
# 62.5-62.875, 111-111.75: two slides from the edges meet on the same three keys (6.7-9.3) and part
# again (at 111 wobbling by 2.7 keys every 12 ticks on the way out). Two slides on the same keys are
# saved ambiguously, and two hands on three keys do not fit: they meet side by side, a half each, and
# go back out straight.
for key, cell, w, mid, out in ((2, 0, 5, 5, 0), (13, 11, 5, 8, 13)):
    l = e.long(62.5, key)
    l.points = [(l.tick, cell, w, True), (e.t(62.5625), mid, 3, False), (e.t(62.75), mid, 3, cell > 8), (e.t(62.8125), out, 3, False), (l.last, out, 3, True)]
for key, cell, mid in ((1, 0, 4), (13, 12, 8)):
    l = e.long(111, key)
    l.points = [(l.tick, cell, 4, True), (e.t(111.0625), mid, 4, False), (e.t(111.375), mid, 4, cell > 8), (e.t(111.4375), cell, 4, False), (l.last, cell, 4, True)]
# 83.25-84, 99-99.625: a stair of one-lane critical keys 1/8 apart, one lane a step, beside the slide
# that widens (narrows) at the left edge; at 83 it goes on into the hold at 84 on the edge. Rounded one
# by one, two neighbours shared a key (10-11, 14-15). As charting.md's stairs: 2 keys wide, 2 a step,
# up to the hold at 84 (2-4 ... 12-14, the hold 14-16) and down from the edge at 99 (14-16 ... 4-6).
for i, key in enumerate((6, 8, 10, 10, 12, 14)): e.place(83.25 + i / 8, key, 2 + 2 * i, 2)
for i, key in enumerate((14, 14, 12, 10, 10, 8)): e.place(99 + i / 8, key, 14 - 2 * i, 2)
# AIRs the draft took off because it splits hands at key 8 (a key across the middle):
# 12: the right hand flicks 4-16 out while the left one lets go of its slide; the full-width flick at
# 12.25 is the left hand's. 17.75: 4-12 is the left hand's (the right one ends its slide on 12-16 then),
# and its next is the slide head at 18.
e.air(12, 10, 'AUR'); e.air(17.75, 8, 'AUL')
# 42.875-43.125: the flicks at 42.875 (0-8) and 43.125 (4-12) are both the left hand's (the right one
# ends its slide on 12-16 at 43.125), 0.23 s apart: only the last; the right hand's next is at 43.375.
e.air(42.875, 4, ''); e.air(43.125, 8, 'AIR')
# 119.25: as at 117.25 on the other side, the hand at the edge flicks up before the other one plays
# the two full-width keys after it, the last flicked.
e.air(119.25, 10, 'AIR')
# Other flicks without an AIR are one hand's runs closer than 0.25 s (every beat at 260 BPM is 0.23 s):
# only the last of each is lifted (draft), as at 4.75-6, 30.5-31.75, 46.5-48, 116-117.5, 120-122.
save(e, 250, 36)
