"""Hello, Worker MASTER"""
from song import *
e = start()
# 62: the two short lifts before the last fill, with a rest up to 63.
# 63.875: the outward pair that ends it. Both hands stay up and come
# down together on the full-width closing strip.
for m, x, end, y in ((62.625, 5, 63, 0), (62.625, 12, 63, 8),
                     (63.875, 0, 64.25, 0), (63.875, 8, 64.25, 8)):
    e.line(m, x, end, y)
# 8 and 16, mirrored: a gold key is flicked up while the other hand
# swings a strip out and back. The free hand waits in the air.
e.line(8.875, 5, 9.25, 0)
e.line(16.875, 7, 17.25, 12)
save(e, 286, 28)
