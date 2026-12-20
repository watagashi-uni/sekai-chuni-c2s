"""Hello Builder MASTER"""
from song import *
e = start()
# 2 and 4: one arm stays up over the partner's narrowing
# shape, then comes back to the first narrow tap.
for m, x, y in ((2, 11, 11), (4, 0, 3)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 19: land from the last paired hold and tap. The broad ups
# at 21, 47 and 49 hang upright into the next double strike.
e.long(19.25, 5).ex = True
e.line(19, 0, 19.25, 5)
e.line(19, 5, 19.25, 12)
for m in (21, 47, 49):
    e.kind(m, 0, 'CHR')
    e.line(m, 0, m+.25)

# 52-55: keep the original two crossing strips and their
# tremolo. Raise both at the fan, then land left first.
e.line(54.75, 0, 55, 0)
e.line(54.75, 8, 55+1/12, 11)
save(e, 387, 29)
