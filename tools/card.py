"""Draws one card a chart: a polygon that says what is hard in it, a curve that says where, and its techniques in words.

  card.py out.png chart.c2s [--title T] [--font F]

The polygon has a corner for each technique (scores.AROUND). The number, and how far out the corner is, says how many in a
hundred official charts of about the same constant have less of it, or easier; the broken line is at 50. (Not the score against
all charts: from 15 on that is near 100 all around.) 无: there is none in the chart. From HIGH on a number is coloured.
The last corner is 慢速 (slow.py), which only the official charts that have slow parts are beside.

The curve: time goes to the right, and it is as high as the moment is hard (强度, strain.py); the band is the hardest stretch,
and the blue line below is where it scrolls slowly.
"""
import argparse
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import patterns
import strain
from c2s import RES, load_c2s
from fingers import perform
from play import fit, font
from rate import rate
from scores import AROUND, shown
from slow import times

PINK, AMBER, YELLOW = (255, 96, 150), (255, 170, 60), (255, 220, 70)
INK, SOFT, FAINT, HOT, WHITE, BLUE = (40, 34, 60), (110, 100, 130), (169, 162, 184), (214, 40, 92), (255, 255, 255), (52, 120, 220)
PAGE = ((255, 243, 196), (255, 214, 222))   # from the upper left to the lower right
WIDTH, HEIGHT, FINE = 1500, 900, 2
COLUMNS = 72         # of the curve
HIGH = 0.8           # a share from which on a corner is marked
TYPE = 0.7           # a chart is of the type of what it has more of than this share of the charts of its constant,
SECOND = 0.7         # and of a second one that stands out at least this much as the first
POORLY = ('speed', 'move', 'AIR')   # read from the notes less surely than the others: no chart is of their type
# More than one official chart in three has none of these, so that a trace is more than others have: a chart is of their type only with their tag.
SELDOM = ('Split Trill', 'Tateren', 'USAO', 'Cyaegha', 'Train', 'Tap Slides')
CORE = 0.12          # how far out a share of 0 is, of the whole way: so that a polygon with low corners keeps a body


def mix(a, b, f): return tuple(round(p + (q - p) * f) for p, q in zip(a, b))


def curve(chart, perf, columns=COLUMNS):
    """How hard each of so many equal parts of the chart is at most, from its first note to its last."""
    points = strain.curve(chart, perf, 0.25)
    if not points: return [0.0] * columns
    first, last = points[0][0], points[-1][0]
    high = [0.0] * columns
    for s, v in points:
        i = min(columns - 1, max(0, int((s - first) / max(1e-6, last - first) * columns)))
        high[i] = max(high[i], v['level'])
    return high


def part_of(mark):
    """0 to 1: the share of official charts of its constant that have less of a technique; 0 if there is none of it."""
    return min(0.99, max(0.01, mark['relative'] / 100 + 0.5)) if mark['score'] > 0 else 0.0


def kind_of(tags, marks):
    """The one or two techniques a chart has the most of beside others of its constant, if that is clearly more; of equal ones, the clearer tag."""
    share = {k: part_of(marks[k]) for k in AROUND if k in marks and k not in POORLY and (k in tags or k not in SELDOM)}
    best = sorted((k for k in share if share[k] >= TYPE), key=lambda k: (-share[k], tags.index(k) if k in tags else len(tags)))[:2]
    return best if len(best) < 2 or share[best[1]] - 0.5 >= SECOND * (share[best[0]] - 0.5) - 1e-9 else best[:1]


def reach(share): return CORE + (1 - CORE) * min(1.0, max(0.0, share))


def at(center, radius, k, corners):
    turn = math.radians(360 * k / corners - 90)
    return center[0] + radius * math.cos(turn), center[1] + radius * math.sin(turn)


def big(points): return [(x * FINE, y * FINE) for x, y in points]


def tinted(img, mask, stops, box, opacity):
    """Lays a run of colours, from the upper left of the box to its lower right, over the picture where the mask is."""
    n = 64; ramp = Image.new('RGB', (n, n)); at_ = ramp.load()
    for y in range(n):
        for x in range(n):
            f = (x + y) / (2 * n - 2) * (len(stops) - 1); i = min(int(f), len(stops) - 2); at_[x, y] = mix(stops[i], stops[i + 1], f - i)
    box = [round(v * FINE) for v in box]; ramp = ramp.resize((box[2] - box[0], box[3] - box[1]), Image.Resampling.BICUBIC)
    img.paste(ramp, box[:2], mask.crop(box).point(lambda v: round(v * opacity)))


def polygon(img, center, size, shares):
    """Shares of 0 to 1, from the top clockwise."""
    g = ImageDraw.Draw(img); n = len(shares); line = mix(WHITE, SOFT, .25)
    ring = lambda share: [at(center, size * reach(share), k % n, n) for k in range(n + 1)]
    g.polygon(big(ring(1)), mix(WHITE, PAGE[0], .15))
    for k in range(n): g.line(big([center, at(center, size, k, n)]), mix(WHITE, SOFT, .13), FINE)
    for share in (0.25, 0.75, 1): g.line(big(ring(share)), line, FINE, joint='curve')
    tips = [at(center, size * reach(v), k, n) for k, v in enumerate(shares)]
    mask = Image.new('L', img.size); ImageDraw.Draw(mask).polygon(big(tips), 255)
    tinted(img, mask, (PINK, AMBER, YELLOW), (center[0] - size, center[1] - size, center[0] + size, center[1] + size), .62)
    half = ring(0.5); long = math.dist(half[0], half[1]); dashes = 2 * round(long / 12) + 1
    for p, q in zip(half, half[1:]):
        for i in range(0, dashes, 2): g.line(big([(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f) for f in (i / dashes, (i + 1) / dashes)]), mix(WHITE, SOFT, .75), 2 * FINE)
    g.line(big(tips + tips[:2]), PINK, 4 * FINE, joint='curve')
    for (x, y), v in zip(tips, shares):
        if v < HIGH: continue
        for r, color in ((8, PINK), (4.5, WHITE)): g.ellipse([c * FINE for c in (x - r, y - r, x + r, y + r)], color)


def smooth(values):
    v = [values[0], *values, values[-1]]
    return [(a + 2 * b + c) / 4 for a, b, c in zip(v, v[1:], v[2:])]


def card(facts, title='', typeface=None):
    """facts: of facts_of(), or the same of a chart that is not here."""
    size = lambda n: font(n * FINE, typeface)[0]
    head, body, small, number, label = size(38), size(23), size(19), size(25), size(19)
    name = next((f for f in map(size, range(44, 27, -2)) if f.getlength(title) <= 610 * FINE), size(28))
    img = Image.new('RGB', (WIDTH * FINE, HEIGHT * FINE)); tinted(img, Image.new('L', img.size, 255), PAGE, (0, 0, WIDTH, HEIGHT), 1)
    panes = [(50, 236, 670, 556), (50, 580, 670, 850), (700, 50, 1450, 850)]
    shadow = Image.new('L', img.size)
    for x0, y0, x1, y1 in panes: ImageDraw.Draw(shadow).rounded_rectangle([v * FINE for v in (x0, y0 + 8, x1, y1 + 8)], 26 * FINE, 60)
    img.paste(mix(PAGE[1], INK, .5), (0, 0), shadow.filter(ImageFilter.GaussianBlur(12 * FINE)))
    g = ImageDraw.Draw(img)
    for p in panes: g.rounded_rectangle([v * FINE for v in p], 26 * FINE, mix(WHITE, PAGE[0], .12))
    def text(x, y, words, face, color=INK, anchor='ls'): g.text((x * FINE, y * FINE), words, color, face, anchor=anchor)
    wide = lambda words, face: face.getlength(words) / FINE
    # who it is
    text(54, 104, fit(title, name, 610 * FINE), name)
    pill = facts['constant']; w = wide(pill, head) + 44
    g.rounded_rectangle([v * FINE for v in (54, 132, 54 + w, 188)], 28 * FINE, PINK); text(54 + w / 2, 173, pill, head, WHITE, 'ms')
    text(54 + w + 22, 155, facts['said'], small, SOFT); text(54 + w + 22, 184, facts['line'], small, SOFT)
    # where it is hard
    left, right, top, low = 82, 638, 318, 512; parts = smooth(facts['curve']); lo, hi = facts['level'] - 3.5, max(facts['level'] + 1.2, *facts['curve'])
    text(82, 284, '哪里难', body)
    x = lambda i: left + (right - left) * i / (len(parts) - 1)
    line = [(x(i), low - (low - top) * min(1, max(0, (v - lo) / (hi - lo)))) for i, v in enumerate(parts)]
    mask = Image.new('L', img.size); ImageDraw.Draw(mask).polygon(big([(left, low), *line, (right, low)]), 255); tinted(img, mask, (PINK, AMBER, YELLOW), (left, top, right, low), .45)
    for a, b, words in facts['hard'][:1]:
        a, b = (left + (right - left) * min(1, v / facts['seconds']) for v in (a, b)); mask = Image.new('L', img.size)
        ImageDraw.Draw(mask).rounded_rectangle([v * FINE for v in (a, top - 6, max(b, a + 8), low)], 6 * FINE, 255); tinted(img, mask, (PINK, PINK), (a - 2, top - 8, max(b, a + 8) + 2, low + 2), .28)
        text(right, 283, fit(words, small, 440 * FINE), small, SOFT, 'rs')
    g.line(big(line), PINK, 4 * FINE, joint='curve')
    for a, b in facts['slow']:
        a, b = (left + (right - left) * min(1, v / facts['seconds']) for v in (a, b))
        g.rounded_rectangle([v * FINE for v in (a, low + 1, max(b, a + 6), low + 6)], 2 * FINE, BLUE)
    if facts['slow']: text((left + right) / 2, 541, facts['slowly'], small, BLUE, 'ms')
    text(left, 541, '0:00', small, SOFT); text(right, 541, clock(facts['seconds']), small, SOFT, 'rs')
    # in words
    text(82, 628, '配置', body); tx, ty = 82, 652
    for words in facts['tags'] or ['没有']:
        w = wide(words, body) + 32
        if tx + w > 642: tx, ty = 82, ty + 52
        if ty + 42 > 836: break
        g.rounded_rectangle([v * FINE for v in (tx, ty, tx + w, ty + 42)], 21 * FINE, mix(WHITE, PINK, .16)); text(tx + w / 2, ty + 30, words, body, anchor='ms'); tx += w + 10
    # what is hard in it
    text(734, 108, facts['kind'], head)
    center, r = (1075, 452), 236; shares = facts['shares']
    polygon(img, center, r, [v for _, v in shares])
    for k, (words, v) in enumerate(shares):
        px, py = at((0, 0), 1, k, len(shares)); px, py = center[0] + px * (r + 46) * 1.05, center[1] + py * (r + 40)
        text(px, py - 3, words, label, INK if v >= HIGH else SOFT, 'ms'); text(px, py + 23, f'{100 * v:.0f}' if v else '无', number, HOT if v >= HIGH else INK if v else FAINT, 'ms')
    text(center[0], 806, '比百分之几的同定数官方谱更多、更难，虚线是 50', small, SOFT, 'ms')
    text(center[0], 833, '慢速只和有慢速段的官方谱比', small, SOFT, 'ms')
    return img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


def clock(seconds): return f'{int(seconds) // 60}:{int(seconds) % 60:02}'


def facts_of(chart, perf):
    said = rate(chart, perf); marks = said['scores']
    seconds = max([chart.seconds(x.end) for x in perf.touches] + [1.0])
    named = lambda kinds, by='、': by.join(patterns.KINDS[k].removesuffix('配置') for k in kinds)
    lo, hi = said['interval']['80']; kinds = kind_of(said['tags'], marks)
    hard = [(chart.seconds(x['from'] * RES), chart.seconds(x['to'] * RES), x['kinds'][:3]) for x in said['hardest']]
    slow = [p for p in said['slow']['places'] if p['share'] >= 0.02]
    return {'constant': shown(said['constant']), 'level': said['constant'], 'said': f'程序估的定数，多半在 {shown(lo)}～{shown(hi)}',
        'line': f"{len([x for x in perf.touches if x.kind != 'AIR'])} 键，{clock(seconds)}", 'curve': curve(chart, perf), 'seconds': seconds,
        'hard': [(a, b, f'最难在 {clock(a)}' + ('，' + named(k) if k else '')) for a, b, k in hard],
        'tags': [patterns.KINDS[t] for t in said['tags']], 'kind': named(kinds, '＋') + '型' if kinds else '没有明显的类型',
        'shares': [(patterns.KINDS[k].removesuffix('配置'), part_of(marks[k])) for k in AROUND] + [('慢速', min(99, said['slow']['score']) / 100)],
        'slow': [(chart.seconds(p['from'] * RES), chart.seconds(p['to'] * RES)) for p in slow], 'slowly': '蓝线：慢速 ' + times({'slowest': min(p['slowest'] for p in slow), 'fastest': max(p['fastest'] for p in slow)}) if slow else ''}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('out', type=Path); ap.add_argument('chart', type=Path); ap.add_argument('--title'); ap.add_argument('--font')
    a = ap.parse_args()
    chart = load_c2s(a.chart); perf = perform(chart)
    card(facts_of(chart, perf), a.chart.stem if a.title is None else a.title, a.font).save(a.out)


if __name__ == '__main__': main()
