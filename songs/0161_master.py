"""magic number MASTER"""
from song import *

e = start()
# m10, 13, 29, 37 and 39: these are separate strokes with
# a visible 125 ms rest. Keep every original attack. In m29
# and 37 each of the three diagonals starts on its own beat.

# m7.4375: the full-width gold up leaves five sixteenths
# free. Sustain it for three and come down for the next run.
e.line(7.4375, 7, 7.625)
save(e, 161, 30)
