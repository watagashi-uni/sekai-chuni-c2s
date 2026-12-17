"""バグ MASTER"""
from song import *
e = start()
# m13.5 and 17.5. The outside hand flicks first. The hand
# tapping the middle can flick back across the wide hit, so the
# two lifts 0.161 s apart are on different hands.
e.air(13.5, 2, 'AUL')
e.air(17.5, 13, 'AUR')

# m57.5. The narrow oscillation is one short slide. Preserve all
# its turns. At m60.5 and 64.5 the outside taps change sides.
# Give each centre flick to the hand opposite the outside tap.
e.air(60.5, 6, 'AUL')
e.air(64.5, 9, 'AUR')
save(e, 248, 32)
