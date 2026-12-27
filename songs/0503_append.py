"""超最終鬼畜妹フランドール・Ｓ APPEND"""
from song import *
from draft import path
e = start(2)
# 32 (PJSK 30): the right hand flicks out. The left has an
# ordinary tap and a guide that swings out and returns to a
# left flick. Ride that arc on the ground and lift on its end.
guide, = (g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(32))
e.cut(32, 1)
e.cut(33, 6)
arc_points = [(e.t(32.5), 13, 3, True) if q[0] == e.t(32.5) else q
              for q in path(guide) if q[0] < e.t(33)]
arc_points.append((e.t(33), 5, 3, True))
e.c.longs.append(Long('SLD', arc_points, air='AUL'))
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
# 49.5-58 (PJSK 47.5-56): the trace ribbon lasts nearly ten
# seconds. Follow the gold attacks, marking the two same-side
# turns as steps. Keep the independent keys under the other hand.
removed = e.clear(49.5, 58 + 1/384, ('FLK',))
assert removed == 133
e.cut(49.8125, 7)       # a narrow critical trace inside the fan
e.drop(49.9375, 7)      # the last two traces already form its tip

# 49.5: the three guides contract onto the same two centre keys.
# Follow their outline. A finger on the middle can stay there.
e.cut(49.5, 8)
e.slide((49.5, 5, 11), (49.53125, 3, 13, False), (49.5625, 0, 16),
        (49.96875, 7, 2), ex=True)

# 50-51: a sweep out, a quarter bar at rest on the edge and a
# sweep back. The half-bar accent stays under the opposite hand.
for m, x in ((50, 0), (51, 11)):
    e.cut(m, x)
    e.glide(5, (m, x), (m + .125, 5 if x == 0 else 6),
            (m + .375, 11 - x), (m + .625, 11 - x),
            (m + .875, 5 if x == 0 else 6), (m + 1, x), ex=True)

# 52-53: four half-bar sweeps turn on the middle beat.
# 56: the shorter reach leaves the opposite accent in place.
for m in (52, 52.5, 53, 53.5, 56, 56.5):
    x = 0 if m == int(m) else 12
    step = 5 if m < 56 else 6
    e.cut(m, x)
    e.glide(4, *((m + i / 8, y if x == 0 else 12 - y)
                 for i, y in enumerate((0, step, 8, step, 0))), ex=True)

# 54-55: the runs narrow towards the middle. At 55 and 56 the
# next attack is right at the tip. Open both sides evenly into
# the step, keeping the corner sharp. Release only for a jump
# back across the field to the other edge.
for m in (54, 54.5, 55, 55.5):
    left = m < 55
    e.cut(m, 0 if left else 12)
    e.slide((m, 0 if left else 12, 4), (m + 1/16, 1.75 if left else 10.75, 3.5, False),
            (m + .25, 7, 2), (m + 7/16, 11 if left else 3, 2), ex=True)
for m, key, x in ((55, 13, 10.75), (56, 1, 1.75)):
    before, after = e.long(m - .5, 0 if key == 13 else 12), e.long(m, key)
    before.points[-1] = (e.t(m - 1/16), x, 3.5, False)
    before.points.extend(after.points)
    e.c.longs.remove(after)

# 57: four rightward answers. Only the last goes all the way to
# the right flick at 58, as the left hand starts two real slides.
for i, (x, end) in enumerate(((4, 13), (3, 12), (1, 11), (0, 9))):
    m = 57 + i/4
    e.cut(m, x)
    # One step on the eighth, both edges straight through the sixteenth.
    mid = x + round((end - x) * 2/3)
    pts = [(m, x, 4), (m + 1/16, (x + mid)/2, 3.5, False),
           (m + 1/8, mid, 3), (m + 3/16, end, 3, i < 3)]
    if i == 3: pts.append((58, 12, 4))
    e.slide(*pts, ex=True, air='AUR' if i == 3 else '')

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

# 92.625 (PJSK 90.625): both traces after the right pickup
# travel left. Leave the tap on the other hand at 92.75.
e.flow(92.625, 92.75)

# 16 and 28: hold both flicks up to the next chord.
for m, x in ((16.875, 4), (16.875, 12), (28.875, 0), (28.875, 11)):
    e.line(m, x, m+0.25, x)
# 75 and 78: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((75.25, 0, 0), (78.25, 12, 11)):
    e.line(m, x, m+0.25, y)

# 27.75-28: take the short fans to either edge and lift while the other
# hand taps. At 31.75 the first rightward fan releases as the second
# starts from the left.
e.air(27.75, 11, 'AUR')
e.air(28, 0, 'AUL')
e.air(31.75, 11, 'AUR')

# 84.75: the left tips release together. Brush off the right gold hit
# through the first trace beside it as well as the three continuing
# left.
e.add('FLK', 84.75 + 3/384, 8, 5, flick='L')
e.flicks(84.75 + 3/384, 3/384, 'LLLL')

# 102.5 (PJSK 100.5): the preceding right stroke brushes the
# critical left tap. Keep its gold head on the out-and-back slide.
e.long(102.5, 0).ex = True

# 37 and 40.84375 (PJSK 35 and 38.84375): protect the half-chord the
# returning brush passes through. Keep the outer stroke on the
# opposite hand.
e.kind(37, 4, 'CHR')
e.kind(40.84375, 8, 'CHR')
save(e, 503, 35)
