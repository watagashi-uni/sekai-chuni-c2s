"""い〜やい〜やい〜や MASTER"""
from song import *
e = start()
# m21: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# 12.75: one actual tap, four short guides alternating with headless
# strips, then the up release. Keep the four-tick jumps and the rests
# between them in one slide. No fresh press on the last switch.
assert e.clear(12.75, 13) == 6
e.drop(12.9375, 8)
steps = [(12.75, 8, 5)]
for i, x in enumerate((11, 8, 11, 8)):
    m = 12.75 + i/16
    steps.extend([(m + 4/384, x, 5, False), (m + 1/16, x, 5)])
e.slide(*steps, air='AIR')

# m47: lift the shorter arm while the longer one widens.
e.cut(47.5, 5)
e.long(47.25, 5).air = 'AIR'

# m43: the guide ends on a flick. Lift from the strip.
e.long(43, 11, end=True).air = 'AUR'

# m48.375: The expanding four-hit runs lift towards the same edge.
e.air(48.375, 3, 'AUR')
e.air(48.625, 5, 'AUR')
e.air(52.375, 8, 'AUL')
e.air(52.625, 3, 'AUL')

# m14.625: carry the lifts across the gap to the next keys.
e.line(14.625, 3, 14.875, 5)
e.line(14.625, 11, 14.875, 12)
e.line(53.25, 3, 53.5, 0)
e.line(53.25, 8, 53.5, 12)

# m1-4: trace pairs drift away from three real strikes.
for m, x in ((1, 8), (2, 5), (3, 11)):
    e.follow(m, x)
# m38-40: keep each group of three edge traces under one hand.
for m, x in ((38, 0), (39, 13), (40, 0)):
    e.clear(m + .25, m + .76, kinds=('FLK',), keys=(x, x + 3))
    e.hold(m + .25, m + .75, x, 3, ex=True)

# 14 and 35: alternate the releases over the rests, starting on the
# left.
for m, x, y in ((14.25, 0, 3), (35.75, 11, 11)):
    e.line(m, x, m+0.125, y)
# 18: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(18.625, 0, 18.875, 0)
# 35: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(35, 0, 35.125, 3)
# 35: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(35.25, 11, 35.375, 8)
# 51 and 59: carry the right slide releases across the gaps to the next
# hits.
for m, x in ((51.75, 8), (59.75, 11)):
    e.line(m, x, m+0.125, x)
# 59: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(59.5, 0, 59.75, 0)

# 56.375: the critical trace starts a second strip opposite
# the real slide. Their middle contact is already marked on
# the first. Keep both arms crossing to the two edge ups.
e.guide_up(56.375, 0, 56.75, via=(56.5,))

# 31: one hand keeps the alternating arcs. Hold the other
# up through three critical ups, moving on the middle beat.
e.up_run(31, 31.5, 3, actions=(31.25,))
# 47: this time the second pulse starts the shorter branch.
# Land there, lift off that branch and then off the main tip.
e.kind(47, 3, 'CHR')
e.cut(47.25, 3)
e.line(47, 3, 47.25, 5)

# 53: the four short guides form one left-hand zigzag. Keep every
# still section, lifting off the last one with the right tap.
e.lead_in(53, 3, 4, 0)
for m, x, y in ((53.0625, 0, 3), (53.125, 3, 0), (53.1875, 0, 3)):
    e.lead_in(m, x, 4, y, tail=True)
save(e, 670, 27)
