"""チュルリラ・チュルリラ・ダッダッダ！ MASTER"""
from song import *
e = start()
# m38.75 and 46.75. One hand stays on the long wave, the
# other takes four flicks at 273 ms intervals. At m55 and
# 57 keep the short holds beside the long arcs separate.

# m110. Both hands can lift on the opening pair. Leave the
# first centre left down 182 ms later. Then right, left,
# right with 273 ms between the two right-hand lifts.
e.air(110, 14, 'AUR')
e.air(110.25, 8, 'AUR')
e.air(110+5/12, 8, 'AUL')
save(e, 88, 31)
