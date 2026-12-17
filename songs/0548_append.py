"""ぼくのかみさま APPEND"""
from song import *
e = start()
# 19, 51.5: keep the shaking strips with every lateral jump.
# 20, 24: three separate short holds step across, each starting on
# a critical tap. At 56 and 58 the same hand changes lead into
# widening slides. At 60 only the outside pair of the four taps
# starts strips. Give each strip the yellow head of its own tap
# and leave both middle taps available to the thumbs.
for m, keys in ((20, (0, 7, 12)), (24, (11, 5, 1)),
                (56, (12, 0, 9)), (58, (0, 8, 3))):
    for i, key in enumerate(keys):
        at = m + i/4
        e.cut(at, key)
        e.long(at, key).ex = True
for key in (0, 12):
    e.cut(60, key)
    e.long(60, key).ex = True
# 54: all four arcs close onto 7-9. Preserve their separate starts
# and the single upward flick where they meet.
save(e, 548, 27)
