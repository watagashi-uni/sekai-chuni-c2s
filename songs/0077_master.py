"""ワーワーワールド MASTER"""
from song import *
e = start()
# 7: both chords are on the same keys on either side of the
# rest. The original left up can stay there until its own landing.
e.kind(7.25, 1, 'CHR')
e.line(7.25, 1, 7.625, 1)
save(e, 77, 29)
