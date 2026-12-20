"""人生 EXPERT"""
from song import *
from draft import guard
e = start()
# 11.4375: lift off both edges after the alternating zigzags
# and land together with the next phrase. Leave the right
# lift at 54 alone in the slow scroll.
e.line(11.4375, 1, 12, 1)
e.line(11.4375, 12, 12, 9)
# 100-102: left, right and left are three separate curves.
# Keep the pickups on adjacent keys, including the first
# one after the two right-hand taps at the end of 100.
# The last curve can catch the first 16th on the way out.
e.kind(102.0625, 5, 'CHR')
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 370, level=31)
