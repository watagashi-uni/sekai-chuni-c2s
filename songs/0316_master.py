"""ひつじがいっぴき MASTER"""
from song import *
e = start()
# 28: the crossed strips end in a double lift. Both hands stay up; the
# left one comes down on the first key of the run, the right one on
# the third, its next key.
e.line(28.375, 4, 28.625, 0)
e.line(28.375, 8, 28.875, 8)
# 44.75: a hold and a strip end together with a flick. Both hands come
# down on the full-width pair that opens the quiet part.
e.line(44.75, 0, 45, 0)
e.line(44.75, 13, 45, 8)
# 83.875: the left hand is flicked up and has nothing until 84.5, where
# the shaking strip starts. The right one holds its strip meanwhile.
e.line(83.875, 5, 84.5, 0)
save(e, 316, 28)
