"""ワーワーワールド MASTER"""
from song import *
e = start()
# 7: both chords are on the same keys on either side of the
# rest. The original left up can stay there until its own landing.
e.kind(7.25, 1, 'CHR')
e.line(7.25, 1, 7.625, 1)

# 55: carry the right flick straight up to the next tap.
e.line(55.25, 8, 55.5, 11)
# 61: carry the right flick straight up to the next slide.
e.line(61.375, 12, 61.625, 12)
save(e, 77, 29)
