"""Be The MUSIC! MASTER"""
from song import *
e = start()
# 7 and 78: keep the outside double lift. At 77 the slide
# releases right before the next right-hand accent.
e.air(7.25, 12)
e.air(78.25, 0)
e.long(77, 12, end=True).air = 'AUR'
# 13: let the raised hand come back from the left edge.
e.line(13.75, 0, 14, 5)

# 19-20: both arms can follow the five outward flick pairs,
# moving left then right at 234 ms per pair. The last single
# lift before them comes back to the first left flick.
e.air(19.875, 5)
e.line(20.125, 0, 20.375, 8)
for m, x, air in ((20.375, 12, 'AUR'), (20.5, 4, 'AUL'),
                  (20.625, 4, 'AUR'), (20.75, 8, 'AUR')):
    e.air(m, x, air)
# 24: the middle and left ups are on opposite hands.
e.air(24.8125, 5)

# 31 and 64: four deliberate full-width flicks over a curve.
# Strike the open side and leave the sliding hand down.
# Protect all four from the hand following the arc. Its early
# contact at the first and last strikes can otherwise cost score.
for m in (31, 64):
    for offset in (.125, .375, .625, .875):
        e.kind(m+offset, 8, 'CHR')
# 32 and 65: let both hands open out through the rest.
for m, x, y in ((32.625, 12, 12), (65.625, 8, 11)):
    e.line(m, 0, m+.375, 0)
    e.line(m, x, m+.375, y)

# 49-50: take the central ups between the offbeat taps;
# use the right hand for both flicks beside the short holds.
e.air(49.75, 4)
e.air(50+7/12, 4, 'AUR')
e.long(50.625, 4).ex = True
# 62: the last left up returns one group inward.
e.kind(62.125, 0, 'CHR')
e.line(62.125, 0, 62.375, 5)

# 19-25: alternate the flicks over the rests, starting on the left.
for m, x in ((19, 0), (20, 8), (21, 0), (23, 8), (24, 0), (25, 8)):
    e.line(m, x, m+0.125, x)
# 19-25: alternate the flicks over the rests, starting on the right.
for m, x, y in ((19.125, 8, 8), (23.125, 0, 0), (24.125, 8, 13), (25.125, 0, 5)):
    e.line(m, x, m+0.1875, y)
# 39 and 72: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((39.6875, 0, 4), (72.6875, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 40 and 73: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((40.6875, 0), (73.6875, 12)):
    e.line(m, x, m+0.1875, x)
# 40 and 73: alternate the slide releases over the rests, starting on
# the right.
for m, x in ((40.875, 12), (73.875, 0)):
    e.line(m, x, m+0.125, x)
save(e, 336, 29)
