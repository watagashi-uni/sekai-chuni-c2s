"""僕らまだアンダーグラウンド MASTER"""
from song import *
e = start()
# 1.75 and 3.75: the first two phrases end in one flick at the edge. The
# other hand plays the downbeat, and the flicked one comes down on the
# long note beside the middle.
e.line(1.75, 12, 2.0625, 7)
e.line(3.75, 0, 4.0625, 5)

# 15.25 and 15.625: the break has a flick on the left, then one on the
# right, with nothing between them and the next key on that side.
e.line(15.25, 0, 15.5, 0)
e.line(15.625, 11, 16.125, 12)

# 39.75: both strips close in the middle and lift before an empty beat.
e.line(39.75, 4, 40, 0)
e.line(39.75, 8, 40, 7)

# 20: carry the right flick straight up to the next tap.
e.line(20.875, 12, 21.125, 12)
# 28: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(28.875, 0, 29.3125, 4)
# 29: carry the left flick straight up to the next tap.
e.line(29.875, 0, 30.125, 0)
save(e, 208, 28)
