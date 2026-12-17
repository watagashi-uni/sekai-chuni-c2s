"""超最終鬼畜妹フランドール・Ｓ APPEND"""
from song import *
e = start(2)
# 32: one guide alone across the bar: the arm goes over, nothing else
e.kind(33, 6, 'CHR'); e.note(33, 6).flick = ''
e.line(32, 1, 33, 6, via=[(32.25, 9, 3, 5.0), (32.5, 12, 3, 5.0), (32.75, 10, 3, 5.0)])
e.c.crushes = [z for z in e.c.crushes if not e.t(32)<=z.tick<e.t(33.6)]
# 33.25 (PJSK 31.25): five flicks on the right. Lift once from the
# first hit and put the four repeats on its line, clear of the left hand.
e.clear(33.25, 33.51, ('FLK',))
e.add('CHR', 33.25, 8, 8)
e.line(33.25, 12, 33.5)
e.plates(*((33.25 + i / 16, 8, 8, 5) for i in range(1, 5)))
# 34-40: a hold at either edge and a run between. All of it stays: a hand covers half the field,
# and the keys between lie against the note it holds, for the thumb. The wide ones in the middle:
for m, cell, w in ((38.875, 4, 8), (38.9375, 5, 6), (39.0625, 5, 6), (39.125, 4, 8)): e.place(m, 8, cell, w)
# 64 (PJSK 62): both sides flick out. Keep the five-key left hit clear
# of the roll that precedes it, with the original lift on each side.
e.long(64, 12, end=True).air = 'AUR'
e.note(64, 1).air = 'AUL'
e.burst(64)
# 82.5 (PJSK 80.5): two slides lift into four rows of repeated flicks.
# Both hands stay up. Preserve each row's original widths as separate plates.
for key in (1, 14): e.line(82.5, key, 82.75)
rows = [n for n in e.c.notes if n.kind == 'FLK' and e.t(82.5) < n.tick <= e.t(82.75)]
assert len(rows) == 12
for n in rows:
    e.c.notes.remove(n)
    e.plates((n.tick / 384 + e.off, n.cell, n.width, 5))
# 104.25-105.42 (PJSK 102.25-103.42): the guide ends on four critical
# hits. Land there instead of slamming through the keys. The random traces
# that follow are a flash under four resting fingers, drawn at their own ticks.
landing = 105.1875
for key in (1, 14): e.line(104.25, key, landing)
e.clear(landing, 105.42)
e.drop(105 + 148/384, 2)
for cell in range(0, 16, 4): e.hold(landing, 105 + 160/384, cell, 4, ex=True)
for n in load_pjsk(sys.argv[1]).notes:
    if n.trace and e.t(landing) < n.tick <= e.t(105 + 160/384):
        m = n.tick / 384 + e.off
        e.draw((m, n.cell + .2), (m, n.cell + n.width - .2), color='BLK')
# 31.5 (PJSK 29.5): the left hand lets go of the hold at 0-4 with a flick to the right, into
# critical traces going right 1/32 on (the slide sweeps() makes of them). Lifted there, it could
# not be down on them 0.036 s later (hands.py): the hold goes on into that slide, no AIR.
h, sweep = e.long(31.5, 0, end=True), e.long(31.53125, 1)
h.kind, h.air = 'SLD', sweep.air
h.points = h.points[:-1] + [(*h.points[-1][:3], False)] + sweep.points
e.c.longs.remove(sweep)

# 36.78125 and 40.75 (PJSK 34.78125 and 38.75): turn once
# after the side hold, then take the later sweep straight left.
# Keep the independent lifts on the other hand.
e.swipe(36.78125, 9, 'LLLLRRRR')
e.swipe(40.75, 10, 'L', head='CHR')
save(e, 503, 35)
