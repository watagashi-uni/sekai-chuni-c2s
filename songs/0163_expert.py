"""the EmpErroR EXPERT"""
from song import *
e = start()
# 34.375-35.625: the right strip folds and shudders through
# three left flicks. Keep all three strikes, then hold the last
# lift to the left pickup at the exact end of the strip.
e.kind(34.875, 2, 'CHR')
e.line(34.875, 2, 35.625, 2)
# 120-124.5: the rapid changes of the inner edge are an effect.
# The right edge stays held through all 130 points.
save(e, 163, 31)
