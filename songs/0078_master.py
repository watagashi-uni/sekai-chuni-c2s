"""ぼうけんのしょがきえました！ MASTER"""
from song import *
e = start()
# m24, 29 and 31. The blocks and oscillations are held slides.
# Leave the moving hand's two flicks opposite each shaking strip.
# m47.875. Right lifts the narrow tip. Left flicks right at m48
# while the right hand lands on the other half of the chord.
# m64.375 and 73-76.875. Keep the cross and both closing slides
# intact through the rapid changes in width at the end.

# 29: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(29.75, 12, 30, 12)
# 58: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(58.625, 0, 58.875, 0)
save(e, 78, 32)
