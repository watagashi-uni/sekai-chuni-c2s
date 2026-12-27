"""パラジクロロベンゼン MASTER"""
from song import *
e = start()
# 52 and 53: the hands cross in two short strips. Each of them flicks
# back out of its strip and strikes its edge 0.24 s later. The draft
# lost the flick at both tips and the opening one of 53, whose
# mirror at 52 it has. 71: two full-width keys, flicked L and then R.
e.long(52.625, 5, end=True).air = 'AUR'
e.long(53.625, 5, end=True).air = 'AUL'
e.air(53.5, 11, 'AUR')
e.air(71.75, 0, 'AUL')

# 32 and 69: both hands are flicked up a beat before the next part.
# They stay up and land on its first pair.
for m, x, y in ((32.75, 5, 0), (32.75, 12, 7), (69.75, 0, 5), (69.75, 8, 12)):
    e.line(m, x, m+.25, y)
# 24 and 61, mirrored: the free hand is flicked up while the other
# swings a strip, and is flicked again on the bar. Up until then.
# The strip has just passed the key at 61, hence gold.
e.kind(61.75, 7, 'CHR')
e.line(24.75, 0, 25, 5)
e.line(61.75, 7, 62, 12)

# 27, 31 and 46: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((27, 4, 0), (31, 8, 12), (46.75, 12, 12)):
    e.line(m, x, m+0.125, y)
# 51: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(51.75, 8, 51.9375, 8)
# 52 and 53: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((52.5, 0), (53.5, 11)):
    e.line(m, x, m+0.125, x)
# 68: alternate the flicks over the rests, starting on the right.
for m, x, y in ((68.25, 5, 8), (68.75, 0, 0)):
    e.line(m, x, m+0.125, y)
# 73 and 74: carry the centre flicks across the gaps to the next taps.
for m in (73.75, 74.25, 74.75):
    e.line(m, 0, m+0.25, 0)
save(e, 275, 28)
