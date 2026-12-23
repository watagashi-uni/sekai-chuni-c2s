"""Draws how to play a c2s: which hand and which finger strikes what, a colour each, how hard it is and what it asks for.

  play.py out.png chart.c2s --hardest [N]                     only the hardest stretch or the N hardest, with a measure before and after
  play.py out.png chart.c2s --overview                        the whole chart at a glance
  play.py out.png chart.c2s [--from M] [--to M] [--title T]   measure by measure

Two columns side by side are 1064 pixels, as wide as a phone and as the overview, so that the names of the fingers
can be read there. --hardest is then about 2400 high, --hardest 3 about 7200, --overview 1000.

Time goes upwards, one column is --rows measures; the columns go on in the next
line after --across of them. The left hand has the cool colours, the right hand
the warm ones, and the finger is written on the key (拇 食 中 环 小; 1-5 without a
Chinese font) where there is room. A wide key several fingers strike is divided
among them. A long note has the colour of the finger that holds it and changes
where it is passed on. Marks: gold edge ExTAP, white edge FLICK, red corners 出张
(struck with the hands crossed), a white bar at both ends: either hand may strike
it. The thin line of each hand goes from strike to strike, an arrow is an AIR in
the colour of the hand that lifts (a hollow one points down), pale green the way
of an AIR HOLD or AIR SLIDE.

The bars on either side of a column say how hard the moment is for that hand
(强度, strain.py; always from LOW to HIGH, so that charts can be compared), the names
to the right of it which technique it is (patterns.py), blue or orange if only
that hand does it. 强度 is on the scale of the constants, but only good to compare
one place with another: the hardest place of a chart is about 1 above its constant.
"""
import argparse
import bisect
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import patterns
import strain
from c2s import RES, load_c2s
from fingers import INDEX, LITTLE, MIDDLE, NAMES, RING, THUMB, perform
from scores import shown

# Within a hand every two of these stay apart, for colour-blind readers as well (OKLab, normal
# vision over 15, protan and deutan over 8); between the hands the family and the word on the key do it.
COLORS = ({THUMB: (143, 253, 222), INDEX: (150, 185, 253), MIDDLE: (48, 199, 122), RING: (118, 91, 213), LITTLE: (72, 132, 94)},
          {THUMB: (232, 228, 95), INDEX: (229, 147, 37), MIDDLE: (245, 85, 124), RING: (252, 176, 197), LITTLE: (128, 120, 39)})
HANDS = ((51, 140, 237), (231, 102, 36))
BACK, FIELD, GRID, BAR, INK, SOFT = (14, 14, 18), (24, 24, 30), (42, 42, 50), (96, 96, 108), (239, 239, 239), (156, 156, 164)
GOLD, WHITE, CROSS, LINE = (255, 214, 64), (255, 255, 255), (255, 70, 70), (120, 170, 120)
STEPS = ((15, 92, 76), (0, 143, 116), (47, 199, 166), (165, 240, 220))   # how hard a passage is, in the overview:
HARD = (0.7, 1.2, 2.0)   # the strengths where the next step begins
FAR = 0.6            # seconds: the line of a hand stops where it rests longer
LOW, HIGH, TOP = 10, 17, 18   # the scale of how hard a moment is for a hand and for both together: 1 moment in 1000 is over it
MARKS = (10, 12, 14, 16)      # with a number: above, there are no constants
MOST = 3             # names of techniques side by side
CELL, KEY, SMALL, WORD, HEAD = 20, 9, 18, 18, 28   # pixels: a key's width and half its height; fonts of fingers, names, title
PACE = 360           # pixels a second: keys on one place 0.05 s apart, about the fastest there is, still have room for the name of the finger
# columns, in pixels: number of the measure, bar of a hand, name of a technique; margins of a field above, below and beside
GUTTER, STRIP, LANE, ABOVE, BELOW, SIDE = 40, 28, 28, 34, 20, 6
TAB = 11             # half a label on a long note
FINE = 2             # long notes and lines are drawn this much larger, then made smooth


# ---- words ----

def font(size, path=None):
    """(font, whether it has Chinese)."""
    if not path:
        try: path = subprocess.run(['fc-match', '-f', '%{file}', ':lang=zh-cn:weight=100'], capture_output=True, text=True, timeout=10).stdout
        except (OSError, subprocess.SubprocessError): path = None
    try: f = ImageFont.truetype(path, size)
    except (OSError, TypeError, AttributeError): return ImageFont.load_default(size), False
    return f, bytes(f.getmask('拇')) != bytes(f.getmask('\uffff'))   # (fc-match names some font even where none has it)


def ink(color):
    """Black or white, whichever reads better on it."""
    return (16, 16, 20) if 0.299 * color[0] + 0.587 * color[1] + 0.114 * color[2] > 120 else WHITE


def upright(text, face):
    """The words from top to bottom as a mask: Chinese one below the other, the rest turned on its side."""
    runs = []
    for ch in text:
        wide = ord(ch) > 0x2e80
        if runs and not wide and not runs[-1][1]: runs[-1][0] += ch
        else: runs.append([ch, wide])
    parts = []
    for run, wide in runs:
        a, b, c, e = face.getbbox(run)
        m = Image.new('L', (max(1, c - a), max(1, e - b)))
        ImageDraw.Draw(m).text((-a, -b), run, 255, face)
        parts.append(m if wide or m.width <= LANE - 4 else m.rotate(-90, expand=True))
    out = Image.new('L', (max(m.width for m in parts), sum(m.height + 2 for m in parts) - 2))
    y = 0
    for m in parts: out.paste(m, ((out.width - m.width) // 2, y)); y += m.height + 2
    return out


def fit(text, face, width):
    """The text, cut short with … if it is longer than that."""
    if face.getlength(text) <= width: return text
    while text and face.getlength(text + '…') > width: text = text[:-1]
    return text.rstrip() + '…'


def mix(a, b, f): return tuple(round(p + (q - p) * f) for p, q in zip(a, b))


# ---- what is on the keys ----

def order(hand, fingers):
    """Fingers as they lie, from the left: the left hand's little finger, the right hand's thumb first."""
    return sorted(fingers, reverse=hand == 0)


def held_by(touch):
    """[(from tick, to tick, hand, fingers)] of a long note."""
    ends = [h[0] for h in touch.held[1:]] + [touch.end]
    return [(a, b, hand, fingers) for (a, hand, fingers), b in zip(touch.held, ends) if b > a]


def room(touches, px):
    """{id of a touch: half the height it is drawn with}: KEY, less where the next one on its keys follows too soon."""
    out, near = {}, []
    for x in touches:
        near = [y for y in near if x.tick - y.tick < RES / 8]
        out[id(x)] = KEY
        for y in near:
            gap = (x.tick - y.tick) * px / RES
            if gap and gap < 2 * KEY + 2 and x.cell < y.cell + y.width and y.cell < x.cell + x.width:
                for z in (x, y): out[id(z)] = min(out[id(z)], max(1, int(gap / 2 - 1)))
        near.append(x)
    return out


def techniques(chart, perf):
    """[(from tick, to tick, kind, hands, worth, one of STEPS)] of the passages worth naming, the most telling first."""
    out = []
    for p in patterns.worth_naming(patterns.find(chart, perf)):
        long = max(0.25, chart.seconds(p.end) - chart.seconds(p.start))
        # those that have a name of their own among players say more than "fast" or "many at once"
        out.append((p.start, p.end, p.kind, p.hands, p.strength * min(p.count, 12 * long) ** 0.5 * (1 if p.kind[0].isupper() or p.kind == '4k' else 0.4),
            bisect.bisect_right(HARD, p.strength)))
    return sorted(out, key=lambda p: -p[4])


def named(chart, perf, chinese=True):
    """Notes for sheet(): the techniques by name."""
    return [(a, b, patterns.KINDS[kind] if chinese else kind, *hands) for a, b, kind, hands, *_ in techniques(chart, perf)]


def beside(notes, tall, lo, hi, px, most=None):
    """Places the notes (the first ones first) beside the measures lo-hi: [(lane, top, bottom, top of the word, note)] in pixels
    from the top. At most `most` stand side by side; what finds no place is left out."""
    kept, H = [], (hi - lo) * px
    for n in notes:
        a, b = max(n[0], lo * RES), min(n[1], hi * RES)
        if n[1] <= lo * RES or n[0] >= hi * RES: continue
        top, foot = H - (b / RES - lo) * px, H - (a / RES - lo) * px
        h = tall(n[2])
        y = min(max(0, (top + foot - h) / 2), H - h)
        p, q = min(top, y) - 5, max(foot, y + h) + 5
        over = [k for k in kept if k[0] < q and p < k[1]]
        if most and any(sum(k[0] <= z < k[1] for k in over) >= most for z in [p, *(k[0] for k in over if k[0] > p)]): continue
        kept.append((p, q, top, foot, y, n))
    out, until = [], []
    for p, q, top, foot, y, n in sorted(kept, key=lambda k: k[:2]):
        lane = next((i for i, u in enumerate(until) if u <= p), len(until))
        until[lane:lane + 1] = [q]
        out.append((lane, top, foot, y, n))
    return out


# ---- the picture ----

def legend(width, small, words, chinese):
    """What the colours and marks mean, in as many lines as it takes: (what to call with a drawing and the height it begins at, its height)."""
    name = (lambda f: NAMES[f]) if chinese else str
    items = []
    def say(d, x, y, text): d.text((x, y), text, SOFT, small, anchor='lm')
    def add(w, text, mark): items.append((w + 7 + small.getlength(text), lambda d, x, y: (mark(d, x, y), say(d, x + w + 7, y, text))))
    for hand, title in enumerate(('左手', '右手') if chinese else ('Left', 'Right')):
        def who(d, x, y, hand=hand, title=title):
            d.text((x, y), title, INK, words, anchor='lm')
            for k, f in enumerate(order(hand, NAMES)):
                a = x + words.getlength(title) + 8 + 30 * k
                d.rounded_rectangle((a, y - 12, a + 27, y + 12), 4, COLORS[hand][f])
                d.text((a + 14, y), name(f), ink(COLORS[hand][f]), small, anchor='mm')
        items.append((words.getlength(title) + 8 + 30 * 5, who))
    box = lambda edge: lambda d, x, y: d.rectangle((x, y - 8, x + 30, y + 8), (70, 70, 78), edge, 3 if edge else 0)
    def ends(d, x, y): box(None)(d, x, y); either(d, x, x + 30, y, 8)
    def cross(d, x, y): corners(d, (x, y - 8, x + 30, y + 8))
    def airs(d, x, y): arrow(d, x + 9, y + 7, 'AIR', HANDS[0]); arrow(d, x + 28, y + 7, 'AIR', HANDS[1])
    def down(d, x, y): arrow(d, x + 9, y + 7, 'ADW', HANDS[0])
    def way(d, x, y): d.line((x, y + 8, x + 18, y - 8), mix(FIELD, LINE, 0.6), 7)
    def scale(d, x, y):
        d.text((x, y), str(LOW), SOFT, small, anchor='lm'); d.text((x + 86, y), shown(HIGH), SOFT, small, anchor='lm')
        for hand in (0, 1): slope(d, [(x + 25 + 28 * hand, y + 8 - 8 * hand), (x + 52 + 28 * hand, y - 8 * hand)], y + 8, HANDS[hand])
    texts = ('ExTAP', 'FLICK', 'either hand', 'hands crossed', 'lift', 'down', 'AIR line', 'at the sides: how hard for the hand')
    if chinese: texts = ('ExTAP', 'FLICK', '左右手都行', '出张', '抬手', '往下', 'AIR 线', '两侧：这只手的强度')
    for text, w, mark in zip(texts, (30, 30, 30, 30, 37, 18, 18, 120), (box(GOLD), box(WHITE), ends, cross, airs, down, way, scale)): add(w, text, mark)
    lines, x = [[]], 0
    for w, mark in items:
        if x and x + w > width: lines.append([]); x = 0
        lines[-1].append((x, mark)); x += w + 22
    def paint(d, left, top):
        for k, line in enumerate(lines):
            for x, mark in line: mark(d, left + x, top + 16 + 34 * k)
    return paint, 34 * len(lines)


def slope(d, line, base, color, thick=2, across=False, wash=0.3):
    """A curve and a paler wash from it down to the base (across: to the side)."""
    ends = [(base, line[-1][1]), (base, line[0][1])] if across else [(line[-1][0], base), (line[0][0], base)]
    d.polygon(line + ends, mix(BACK, color, wash))
    d.line(line, color, thick, 'curve')


def share(value, high=HIGH): return max(0.0, min(1.0, (value - LOW) / (high - LOW)))


def draw(chart, perf, start=0, stop=None, rows=2, px=None, cell=CELL, notes=None, typeface=None, title='', across=None):
    """The measures start-stop, up to 8 of them two columns wide. notes: [(from tick, to tick, text[, hand])] to write beside the field;
    None: the techniques of patterns.py."""
    start = max(0, int(start)); stop = max(start + 1, math.ceil(min(stop or 1e9, length(perf))))
    return sheet(chart, perf, [(start, stop, '', None)], rows, px, cell, notes, typeface, title, across or (2 if stop - start <= 8 else 4))


def pace(chart, a, b):
    """Pixels a measure between the measures a and b, at PACE."""
    return max(240, min(1200, round(PACE * (chart.seconds(b * RES) - chart.seconds(a * RES)) / (b - a))))


def length(perf):
    """Measures until the last note ends (a key on the last line is seen above it)."""
    return max([x.end for x in perf.touches] + [0]) / RES


def hardest(chart, perf, many=1, px=None, cell=CELL, notes=None, typeface=None, title='', across=2, rows=None):
    """The hardest stretches, the hardest first, with a measure before and after that is drawn darker."""
    chinese, parts = font(SMALL, typeface)[1], []
    for k, (a, b, level) in enumerate(strain.places(chart, perf, many), 1):
        lo, hi = a // RES, b // RES + 1
        text = f'最难 {k}：{lo}～{hi} 小节，强度 {shown(level)}' if chinese else f'Hardest {k}: measures {lo}-{hi}, {shown(level)}'
        parts.append((max(0, lo - 1), hi + 1, text, (a, b)))
    if not parts: return draw(chart, perf, px=px, cell=cell, notes=notes, typeface=typeface, title=title, across=across)
    return sheet(chart, perf, parts, rows, px, cell, notes, typeface, title, across)


def sheet(chart, perf, parts, rows=2, px=None, cell=CELL, notes=None, typeface=None, title='', across=2):
    """parts: [(first measure, last, heading, (from tick, to tick) the rest is darker than, or None)], one below the other.
    rows: measures a column; None: so many that each part is one line of columns. px: pixels a measure; None: PACE, where it is slowest."""
    px = px or max(pace(chart, a, b) for a, b, *_ in parts)
    (small, chinese), words, head = font(SMALL, typeface), font(WORD, typeface)[0], font(HEAD, typeface)[0]
    most = MOST if notes is None else None
    notes = named(chart, perf, chinese) if notes is None else notes
    masks = {n[2]: upright(n[2], words) for n in notes if n[2]}
    tall = [min(b - a, rows or max(2, -(-(b - a) // across))) for a, b, *_ in parts]
    cols = []   # (part, column in it, from measure, to, notes)
    for i, (a, b, *_) in enumerate(parts):
        for k, m in enumerate(range(a, b, tall[i])):
            cols.append((i, k, m, min(b, m + tall[i]), beside(notes, lambda t: masks[t].height if t in masks else 0, m, min(b, m + tall[i]), px, most)))
    lanes = max([n[0] + 1 for c in cols for n in c[4]] + [0])
    W, left = round(16 * cell), GUTTER + STRIP
    each = left + W + 2 * SIDE + STRIP + lanes * LANE + 16
    wide = max(min(max(c[1] for c in cols) + 1, across) * each, 760) + 8
    paint, deep = legend(wide - 28, small, words, chinese)
    said = '' if parts[0][2] else f'{parts[0][0]}～{parts[0][1]} 小节' if chinese else f'measures {parts[0][0]}-{parts[0][1]}'
    top = 16 + (42 if title or said else 0)
    where, y = {}, top + deep + 10   # where each line of columns begins
    for i, (a, b, text, _) in enumerate(parts):
        if text: where[i] = y; y += 40
        for line in range(-(-(b - a) // (tall[i] * across))): where[i, line] = y; y += tall[i] * px + ABOVE + BELOW + 8
    img = Image.new('RGB', (wide, y + 6), BACK)
    d = ImageDraw.Draw(img)
    if title or said:
        title = fit(title, head, wide - 50 - words.getlength(said))
        d.text((14, 32), title or said, INK, head, anchor='lm')
        if title and said: d.text((14 + head.getlength(title) + 18, 34), said, SOFT, words, anchor='lm')
    paint(d, 14, top)
    for i, p in enumerate(parts):
        if p[2]: d.text((14, where[i] + 20), p[2], INK, font(23, typeface)[0], anchor='lm')
    scene = Scene(chart, perf, px, cell, small, chinese)
    for i, k, lo, hi, mine in cols:
        x0, foot, H = k % across * each, where[i, k // across] + ABOVE + tall[i] * px, (hi - lo) * px
        img.paste(scene.column(lo, hi, parts[i][3]), (x0 + left, foot - H - ABOVE))
        for q in range(lo, hi): d.text((x0 + GUTTER - 8, foot - (q - lo) * px), str(q), INK, words, anchor='rm')
        for hand in (0, 1):   # how hard
            a, way, long = (x0 + left - 3, -1, STRIP - 6) if hand == 0 else (x0 + left + W + 2 * SIDE + 2, 1, STRIP - 6)
            d.rectangle((min(a, a + way * long), foot - H, max(a, a + way * long), foot), FIELD)
            slope(d, [(a + way * share(scene.strain(lo * RES + q * RES / px)[hand]) * long, foot - q) for q in range(0, H + 1, 4)], a, HANDS[hand], 2, True)
        for lane, a, b, y, n in mine:   # which technique
            x = x0 + left + W + 2 * SIDE + STRIP + 5 + lane * LANE
            color = HANDS[n[3]] if len(n) == 4 else SOFT
            d.line((x, foot - H + a + 1, x, foot - H + b - 1), color, 4)
            if n[2]: d.bitmap((x + 5 + (WORD - masks[n[2]].width) // 2, foot - H + y), masks[n[2]], INK)
    return img


class Scene:
    """One field after another of the same chart."""

    def __init__(self, chart, perf, px, cell, small, chinese):
        self.chart, self.perf, self.px, self.cell, self.small = chart, perf, px, cell, small
        self.name = (lambda f: NAMES[f]) if chinese else str
        self.sec = {}
        struck = [x for x in perf.touches if x.kind != 'AIR']
        self.half = room(struck, px)
        self.way = [[x for x in struck if x.hand == h and x.width <= 12] for h in (0, 1)]
        self.struck = sorted(struck, key=lambda x: -x.width)
        self.ups = {}
        for t, hand in perf.lifts: self.ups.setdefault(t, set()).add(hand)
        c = strain.curve(chart, perf, 0.25)
        self.at, self.level = [s for s, _ in c], [(v['left'], v['right']) for _, v in c]

    def seconds(self, t): return self.sec[t] if t in self.sec else self.sec.setdefault(t, self.chart.seconds(t))

    def strain(self, tick):
        """How hard it is there for the left and for the right hand."""
        s = self.chart.seconds(tick)
        i = bisect.bisect_right(self.at, s)
        if not i or not self.at: return 0.0, 0.0
        if i == len(self.at): return tuple(v - 0.8 * (s - self.at[-1]) for v in self.level[-1])   # (as strain fades)
        f = (s - self.at[i - 1]) / (self.at[i] - self.at[i - 1])
        return tuple(a + (b - a) * f for a, b in zip(self.level[i - 1], self.level[i]))

    def track(self, a, b, touch, X, Y):
        """Where the name of a finger can lie on a long note from tick a until it is passed on at b: [(x, y)], first where no other long note is."""
        others = [x for x in self.perf.touches if x.held and x is not touch and x.tick <= b and a <= x.end]
        open_, covered = [], []
        for k in range(max(1, int((b - a) * self.px / RES / 6))):
            t = min(b, a + 6 * k * RES / self.px)
            c, w = touch.source.at(t)
            m, half = c + w / 2, TAB / self.cell
            if k and Y(t) <= TAB: break
            under = any(x.tick <= t <= x.end and d - half < m < d + v + half for x in others for d, v in [x.source.at(t)])
            (covered if under else open_).append((X(m), Y(t)))
        return open_ + covered

    def column(self, m0, m1, stress=None):
        """The field from measure m0 to m1 with its margins."""
        px, cell, small, name = self.px, self.cell, self.small, self.name
        W, H = round(16 * cell), (m1 - m0) * px
        lo, hi = m0 * RES - BELOW * RES / px, m1 * RES + ABOVE * RES / px
        size = (W + 2 * SIDE, ABOVE + H + BELOW)
        X, Y = lambda c: SIDE + c * cell, lambda t: ABOVE + H - (t - m0 * RES) * px / RES
        tile = Image.new('RGBA', size, BACK + (255,))
        g = ImageDraw.Draw(tile)
        g.rectangle((SIDE, 0, SIDE + W, size[1]), FIELD)
        for q in range((m1 - m0) * 8 + 1):
            y = ABOVE + H - q * px / 8
            g.line((SIDE, y, SIDE + W, y), BAR if q % 8 == 0 else GRID if q % 2 == 0 else (32, 32, 39))
        for q in range(4, 16, 4): g.line((X(q), 0, X(q), size[1]), GRID)
        # long notes, the ways of the hands and of AIR lines: larger, then smoothed
        over = Image.new('RGBA', (size[0] * FINE, size[1] * FINE)); o = ImageDraw.Draw(over)
        U, V = lambda c: X(c) * FINE, lambda t: Y(t) * FINE
        says = []   # (from tick, to tick, touch, text, colour): fingers on long notes
        for x in self.perf.touches:
            if not x.held or x.end < lo or x.tick > hi: continue
            inner = [p[0] for p in x.source.points]
            for a, b, hand, fingers in held_by(x):
                if b < lo or a > hi: continue
                P = [(t, *x.source.at(t)) for t in sorted({a, b, *(t for t in inner if a < t < b)})]
                if a == x.tick: P[0] = (a, *x.source.points[0][1:3])
                color = COLORS[hand][fingers[0]] if fingers else HANDS[hand]
                one, two = [(U(c) + FINE, V(t)) for t, c, w in P], [(U(c + w) - FINE, V(t)) for t, c, w in P]
                o.polygon(one + two[::-1], color + (105,))
                for side in (one, two): o.line(side, color + (235,), 2, 'curve')
                if a > x.tick and a >= lo:   # passed on
                    c, w = x.source.at(a)
                    o.line((U(c), V(a), U(c + w), V(a)), WHITE + (230,), 4)
                    if fingers: says.append((a + 13 * RES / px, b, x, fingers[0], color))
                elif a < m0 * RES and b > m0 * RES + 40 * RES / px and fingers:   # goes on from the column before
                    says.append((m0 * RES + 24 * RES / px, b, x, fingers[0], color))
            c, w = x.source.points[-1][1:3]
            hand, fingers = x.held[-1][1:]
            o.line((U(c) + 2, V(x.end), U(c + w) - 2, V(x.end)), COLORS[hand].get((fingers or (0,))[0], HANDS[hand]) + (255,), 8)
        for l in self.chart.lines:
            for p, q in zip(l.points, l.points[1:]):
                if q[0] >= lo and p[0] <= hi: o.line((U(p[1] + p[2] / 2), V(p[0]), U(q[1] + q[2] / 2), V(q[0])), LINE + (150,), 7 * FINE)
        for hand in (0, 1):
            before = None
            for x in self.way[hand]:
                now = (x.tick, x.cell + x.width / 2)
                if before and before[0] < x.tick and x.tick >= lo and before[0] <= hi and self.seconds(x.tick) - self.seconds(before[0]) < FAR:
                    o.line((U(before[1]), V(before[0]), U(now[1]), V(now[0])), HANDS[hand] + (150,), 2 * FINE)
                if before is None or before[0] < x.tick: before = now
        tile.alpha_composite(over.resize(size, Image.Resampling.BOX)); g = ImageDraw.Draw(tile)
        keys = [(X(x.cell), Y(x.tick) - self.half[id(x)], X(x.cell + x.width), Y(x.tick) + self.half[id(x)]) for x in self.struck if lo <= x.tick <= hi]
        for at, (*_, f, color) in zip(settle([self.track(a, b, t, X, Y) for a, b, t, *_ in says], keys, SIDE, SIDE + W), says):
            if at: g.rounded_rectangle((at[0] - TAB, at[1] - TAB, at[0] + TAB, at[1] + TAB), 4, color); g.text(at, name(f), ink(color), small, anchor='mm')
        # what is struck; the narrow keys last, so that they stay on top
        for x in self.struck:
            if not KEY + 2 <= Y(x.tick) <= size[1] - KEY - 2: continue   # (not half of one)
            x0, x1, y, h = X(x.cell) + 1, X(x.cell + x.width) - 1, Y(x.tick), self.half[id(x)]
            fs = order(x.hand, x.fingers) or [None]
            each = (x1 - x0) / len(fs)
            for k, f in enumerate(fs): g.rectangle((x0 + each * k, y - h, x0 + each * (k + 1), y + h), COLORS[x.hand][f] if f else HANDS[x.hand])
            ex, out = x.kind == 'CHR' or x.held and x.source.ex, x.width < 1.5   # (round a very narrow key, to leave room for the word)
            if ex or x.kind == 'FLK': g.rectangle((x0 - out, y - h - 1, x1 + out, y + h + 1), None, GOLD if ex else WHITE, 3 if h > 6 else 2 if h > 2 else 1)
            for k, f in enumerate(fs):
                if f and h >= KEY - 1 and each >= SMALL - 2: g.text((x0 + each * (k + 0.5), y), name(f), ink(COLORS[x.hand][f]), small, anchor='mm')
            if x.kind == 'FLK' and h >= KEY - 1 and each >= 46:
                for c in (x0 + 7, x1 - 13): g.line((c, y + 4, c + 3, y - 4, c + 6, y + 4), WHITE, 2)
            if x.both: either(g, x0, x1, y, h)
            if x.crossed: corners(g, (x0 - 3, y - h - 4, x1 + 3, y + h + 4))
        for x in self.perf.touches:
            t = x.end
            if not x.air or not lo <= t <= hi: continue
            c, w = x.source.at(t) if x.held else (x.cell, x.width)
            hand = x.held[-1][1] if x.held else x.hand
            if t in self.ups and hand not in self.ups[t]: hand = min(self.ups[t])
            arrow(g, X(c + w / 2), Y(t) - KEY - 3, x.air, HANDS[hand])
        if stress:
            veil = Image.new('RGBA', size); v = ImageDraw.Draw(veil)
            for a, b in ((-9, Y(stress[1]) - KEY - 5), (Y(stress[0]) + KEY + 5, size[1] + 9)):
                if b > a: v.rectangle((0, a, size[0], b), BACK + (135,))
            tile.alpha_composite(veil)
        return tile.convert('RGB')


def settle(tracks, keys, lo, hi):
    """A place for each label, or None: the first on its track [(x, y)] that lies neither on a label placed before nor on one of the
    keys (x0, y0, x1, y1), else right beside the track's first, between lo and hi."""
    out, near = [], 2 * TAB + 2
    def free(x, y):
        return all(abs(x - q[0]) >= near or abs(y - q[1]) >= near for q in out if q) and not any(a - TAB < x < c + TAB and b - TAB < y < d + TAB for a, b, c, d in keys)
    for track in tracks:
        x, y = track[0]
        beside = [(q, y) for q in (x + near, x - near, x + 2 * near, x - 2 * near) if lo + TAB <= q <= hi - TAB]
        out.append(next((p for p in [*track, *beside] if free(*p)), None))
    return out


def either(g, x0, x1, y, h):
    for x in (x0, x1 - 3): g.rectangle((x, y - h - 4, x + 3, y + h + 4), WHITE)


def corners(g, box, size=7):
    a, b, c, e = box
    for x, y, sx, sy in ((a, b, 1, 1), (c, b, -1, 1), (a, e, 1, -1), (c, e, -1, -1)):
        g.line((x, y, x + sx * size, y), CROSS, 3); g.line((x, y, x, y + sy * size), CROSS, 3)


def arrow(g, x, y, air, color):
    dx = {'L': -9, 'R': 9}.get(air[2], 0) if air != 'AIR' else 0
    P = [(x - 8, y), (x + 8, y), (x + dx, y - 15)] if air[1] != 'D' else [(x - 8, y - 15), (x + 8, y - 15), (x + dx, y)]
    g.polygon(P, color if air[1] != 'D' else (20, 20, 26), WHITE if air[1] != 'D' else color, 1 if air[1] != 'D' else 3)   # (down: hollow)


def spread(places, apart, lo, hi):
    """The places (in order, middles of something `apart` wide) moved as little as need be not to touch, nor to leave lo-hi."""
    groups = []   # [sum, number] of those that stand side by side, as if the ones before took no room
    for i, x in enumerate(places):
        groups.append([x - i * apart, 1])
        while len(groups) > 1 and groups[-2][0] / groups[-2][1] > groups[-1][0] / groups[-1][1]: s, n = groups.pop(); groups[-1][0] += s; groups[-1][1] += n
    first = [s / n for s, n in groups for _ in range(n)]
    return [max(lo + apart / 2, min(hi + apart / 2 - len(first) * apart, x)) + i * apart for i, x in enumerate(first)]


def overview(chart, perf, title='', typeface=None, width=1080, many=3, most=8):
    """The whole chart over time: how hard it is for both hands together and for each, the hardest stretches (numbered), and
    below in a line each the techniques it asks for most."""
    (word, chinese), head, little = font(21, typeface), font(HEAD, typeface)[0], font(17, typeface)[0]
    curve = strain.curve(chart, perf, 0.5) or [(0.0, {'level': 0.0, 'left': 0.0, 'right': 0.0})]
    end = max([x.end for x in perf.touches] + [RES])
    long = chart.seconds(end)
    found = techniques(chart, perf)
    sums = {}
    for p in found: sums[p[2]] = sums.get(p[2], 0) + p[4]
    kinds = sorted(sums, key=lambda k: -sums[k])[:most]
    called = {k: patterns.KINDS[k] if chinese else k for k in kinds}
    sides = ('两手', '左手', '右手') if chinese else ('both', 'left', 'right')
    left, right, row = round(max(word.getlength(t) for t in [*called.values(), *sides]) + 52), 18, 34
    X = lambda s: left + (width - left - right) * min(1.0, s / long)
    panels, y = [], 192   # (key of the curve, name, top, height, colour)
    for key, name, h, color in zip(('level', 'left', 'right'), sides, (240, 100, 100), ((200, 200, 208), *HANDS)): panels.append((key, name, y, h, color)); y += h + 14
    axis = y + 8
    lanes = {k: axis + 44 + row * i for i, k in enumerate(kinds)}
    foot = axis + 30 + row * len(kinds)
    big = Image.new('RGB', (width * FINE, (foot + 14) * FINE), BACK); g = ImageDraw.Draw(big)
    F = lambda *v: tuple(x * FINE for x in v)
    hard = [(chart.seconds(a), chart.seconds(b), level) for a, b, level in strain.places(chart, perf, many)]
    spots = [(X(a), max(X(a) + 6, X(b)), level) for a, b, level in hard]
    peak, at = max((v['level'], s) for s, v in curve)   # places are the hardest over 8 seconds: a short one may stand out only here
    if any(a <= at <= b + 1 for a, b, _ in hard): peak = 0   # (the curve comes a little after what is struck)
    for _, _, top, h, _ in panels: g.rectangle(F(left, top, width - right, top + h), FIELD)
    for x0, x1, _ in spots:
        for _, _, top, h, _ in panels: g.rectangle(F(x0 + 1, top, x1 - 1, top + h), (52, 52, 62))
        if kinds: g.rectangle(F(x0 + 1, axis + 28, x1 - 1, foot), (32, 32, 40))
    for step in (1, 2, 4, 8, 16, 32, 64, 128):   # measures between two numbers
        bars = [(X(chart.seconds(m * RES)), m) for m in range(0, end // RES + 1, step)]
        if all(q[0] - p[0] >= 48 for p, q in zip(bars, bars[1:])): break
    for x, _ in bars:
        for _, _, top, h, _ in panels: g.line(F(x, top, x, top + h), GRID, FINE)
        if kinds: g.line(F(x, axis + 28, x, foot), GRID, FINE)
    over = False   # whether a curve goes on above the scale
    for key, _, top, h, color in panels:
        line = [(X(s), v[key]) for s, v in curve if s <= long + 0.5]
        if len(line) > 1: slope(g, [F(x, top + h - h * share(v, TOP)) for x, v in line], (top + h) * FINE, color, 2 * FINE, wash=0.2 if key == 'level' else 0.3)
        for v in MARKS: g.line(F(left, top + h - h * share(v, TOP), width - right, top + h - h * share(v, TOP)), BAR if v == LOW else (62, 62, 72), FINE)
        for x, v in line:
            if v > TOP: g.rectangle(F(x - 3, top - 5, x + 3, top - 1), CROSS); over = True
    for a, b, kind, _, _, hard in sorted(found, key=lambda p: p[5]):
        if kind not in lanes: continue
        x0, x1 = X(chart.seconds(a)), X(chart.seconds(b))
        g.rounded_rectangle(F(x0, lanes[kind] - 8, max(x0 + 4, x1), lanes[kind] + 8), 4 * FINE if x1 - x0 > 8 else FINE, STEPS[hard])
    img = big.resize((width, foot + 14), Image.Resampling.BOX); d = ImageDraw.Draw(img)
    n, whole = sum(x.kind != 'AIR' for x in perf.touches), -(-end // RES)
    told = f'{whole} 小节，{int(long) // 60}:{int(long) % 60:02}，{n} 键' if chinese else f'{whole} measures, {int(long) // 60}:{int(long) % 60:02}, {n} notes'
    title = fit(title, head, width - 50 - word.getlength(told))
    if title: d.text((14, 32), title, INK, head, anchor='lm')
    d.text((14 + (head.getlength(title) + 18 if title else 0), 34), told, SOFT, word, anchor='lm')
    text = '曲线：强度。只用来比较各处，最难处比整首的定数高 1 左右很正常' if chinese else 'Curves: how hard. The hardest place is usually about 1 above the constant of the chart'
    if over: text += '；红条：超出图外' if chinese else '; red: beyond the scale'
    d.text((14, 74), text, SOFT, word, anchor='lm')
    x, text = 14, '色块：每种手法在哪' if chinese else 'Blocks: where each technique is'
    d.text((x, 106), text, SOFT, word, anchor='lm'); x += word.getlength(text) + 16
    for text, mark in zip(('易', '难') if chinese else ('easy', 'hard'), (STEPS, ())):
        d.text((x, 106), text, SOFT, word, anchor='lm'); x += word.getlength(text) + 8
        for color in mark: d.rounded_rectangle((x, 98, x + 24, 114), 3, color); x += 27
        x += 4
    names = sorted(((x0 + x1) / 2, f'最难 {k}（{shown(level)}）' if chinese else f'No. {k}: {shown(level)}') for k, (x0, x1, level) in enumerate(spots, 1))
    for (spot, text), x in zip(names, spread([x for x, _ in names], max([word.getlength(t) for _, t in names] + [0]) + 14, left, width)):
        d.text((x, 154), text, INK, word, anchor='mm'); d.line((x, 170, spot, 190), SOFT, 2)
    if peak > LOW:
        x, y = X(at), panels[0][2] + panels[0][3] * (1 - share(peak, TOP))
        d.ellipse((x - 6, y - 6, x + 6, y + 6), INK, FIELD, 2)
        d.text((x + (12 if x < width / 2 else -12), y - 12), '瞬间最高' if chinese else 'highest', INK, word, anchor='lm' if x < width / 2 else 'rm')
    for _, name, top, h, _ in panels:
        d.text((14, top + h / 2), name, INK, word, anchor='lm')
        for v in MARKS if h > 120 else MARKS[::2]: d.text((left - 8, top + h - h * share(v, TOP)), str(v), SOFT, little, anchor='rm')
    d.text((14, axis + 8), '小节' if chinese else 'measure', SOFT, word, anchor='lm')
    for x, m in bars: d.text((x, axis + 8), str(m), SOFT, word, anchor='mm')
    for k, y in lanes.items(): d.text((14, y), called[k], INK, word, anchor='lm')
    return img


def within(low, high, kind=int):
    """A number on the command line, with a word where it makes no sense."""
    def number(text):
        v = kind(text)
        if not low <= v <= high: raise argparse.ArgumentTypeError(f'{text} is not between {low} and {high}')
        return v
    return number


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('out'); ap.add_argument('chart')
    ap.add_argument('--from', dest='start', type=within(0, 9999, float), metavar='M'); ap.add_argument('--to', type=within(0, 9999, float), metavar='M')
    one = ap.add_mutually_exclusive_group()
    one.add_argument('--hardest', type=within(1, 20), nargs='?', const=1, metavar='N', help='only the hardest stretch, or the N hardest')
    one.add_argument('--overview', action='store_true', help='the whole chart at a glance')
    ap.add_argument('--title', default='', help='written at the top')
    ap.add_argument('--rows', type=within(1, 64), help='measures a column (default 2, of --hardest as many as make one line of columns)')
    ap.add_argument('--across', type=within(1, 64), help='columns side by side (default 2, for more than 8 measures 4)')
    ap.add_argument('--px', type=within(64, 4096), help=f'pixels a measure (default {PACE} a second)')
    ap.add_argument('--cell', type=within(4, 100, float), help=f'pixels a key (default {CELL})')
    ap.add_argument('--font', help='a font file with Chinese')
    a = ap.parse_args()
    if (a.hardest or a.overview) and (a.start, a.to) != (None, None): ap.error('--from and --to do not go with --hardest or --overview')
    if a.overview and (a.rows, a.across, a.px, a.cell) != (None,) * 4: ap.error('--overview has one size: no --rows, --across, --px or --cell')
    if a.to is not None and a.to <= (a.start or 0): ap.error('--to is not after --from')
    chart = load_c2s(a.chart)
    perf = perform(chart) if chart.bpms and all(b > 0 for _, b in chart.bpms) else None
    if not perf or not perf.touches: sys.exit(f'{Path(a.chart).name}：不是谱面，或者没有键')
    if (a.start or 0) >= length(perf): ap.error(f'--from {a.start:g}: the last note ends at measure {length(perf):.2f}')
    cell = a.cell or CELL
    if a.overview: img = overview(chart, perf, a.title, a.font)
    elif a.hardest: img = hardest(chart, perf, a.hardest, a.px, cell, None, a.font, a.title, a.across or 2, a.rows)
    else: img = draw(chart, perf, a.start or 0, a.to, a.rows or 2, a.px, cell, None, a.font, a.title, a.across)
    img.save(a.out)
    print(a.out, img.size)


if __name__ == '__main__':
    main()
