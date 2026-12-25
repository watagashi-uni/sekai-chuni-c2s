"""エピローグに君はいない MASTER"""
from song import *
e = start()

# m6.4583: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(6 + 11/24, 5, 6.625)
e.line(6 + 11/24, 12, 6.625, 7)
e.line(10 + 11/24, 0, 10.625, 4)
e.line(10 + 11/24, 5, 10.625, 9)
save(e, 332, 26)
