"""デーモンロード MASTER"""
from song import *
e = start()

# m54: lift from the closing strip for the central up trace.
for m in (54, 55, 56):
    e.cut(m, 5)
    e.long(m, 5, end=True).air = 'AIR'
save(e, 767, 28)
