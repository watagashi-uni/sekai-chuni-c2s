"""トキヲ・ファンカ MASTER"""
from song import *
e = start()
# 28-33: the hand beside the long zigzag has exactly half
# a second after each up. Land it on the incoming tap or slide
# and keep the three repeated ground strikes in 30 intact.
e.kind(28.25, 13, 'CHR')
e.line(28.25, 13, 28.5, 9)
e.line(29.875, 5, 30.125, 5)
e.long(33, 8).ex = True
e.line(32.75, 9, 33, 8)
save(e, 150, 29)
