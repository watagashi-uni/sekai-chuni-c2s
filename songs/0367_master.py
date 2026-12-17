"""すきなことだけでいいです MASTER"""
from song import *
e = start()
# m0-4. The flashing fan is one continuous slide with jumps
# back to the narrow centre. Keep all of its resets.

# m11.75. The fifth gold hit stays down through four traces
# on the same keys. Give the short hold its original gold
# head, keeping the four preceding taps separate.
e.long(11.75, 7).ex = True

# m64.5. Both hands repeat after 214 ms. Lift only on the
# second pair and preserve the offset between the two halves.
save(e, 367, 31)
