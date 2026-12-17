"""メモリア APPEND"""
from song import *
e = start()
# 3-3.625, 107.75-109.25: the scroll stands still and then leaps. A line's end or a
# plate there hangs in one place and is at the hand at once: nothing to play in them
# 75-82: everything flashes by at 10000 times the speed: PJSK's own keys, nothing in the air
# 91, 107: one big flick and an empty half bar
for m in (91.25, 107.75): e.split(m, 1); e.air(m, 12, 'AUR')
e.burst(91.25)
# the end: the last hand goes up along the guide
last = max(e.c.longs, key=lambda l:(l.last, l.points[-1][1]))
t, cell, w = last.points[-1][:3]
last.air = ''
e.c.lines.append(Line(last.kind, [(t, cell, w, 5.0, False), (e.t(132.5), 14, 2, 7.0, True)]))
# 26-28 (playtest 26.838): PJSK holds four slides that end one after another at 27, 27.25, 27.5
# and 27.75, while a long note with no head goes on from the first and widens over each end in
# turn. Written out, that widening slide begins with a head at 27 and each step to a new width
# shows as one more head: four new presses where PJSK presses nothing. The first slide goes on
# instead, with no head between: it widens over each end as PJSK's does (27.25, 27.5, 27.75) to
# 0-16, and flicks up at 28.
widening = e.long(27, 0)
e.c.longs.remove(widening)
first = e.long(26.984375, 0, end=True)
first.points[-1] = (e.t(27), *first.points[-1][1:3], False)
first.points += [(t, c, w, False) for t, c, w, _ in widening.points[1:-1]] + [(*widening.points[-1][:3], True)]
first.air = widening.air
# 86.5: a genuine gold tap starts the fan of traces. Separate
# the unjudged tip from that tap so the new strike is visible.
e.restrike(86.5, 7)
save(e, 488, 37)
