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
save(e, 275, 28)
