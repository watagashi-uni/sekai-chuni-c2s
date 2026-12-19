"""ステラ MASTER"""
from song import *

e = start()
# m15: keep both diamonds at their original widths.
# m29-30: the returning hand crosses the next pickup; use the
# protected heads from the draft. m89-92: keep every oscillation.
save(e, 64, 30)
