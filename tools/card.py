"""Draws one card a chart: a cut stone with six corners that says what is hard in it, and a spectrum that says where.

  card.py out.png chart.c2s [--title T] [--font F] [--display F]

The stone: a corner for each axis of scores.PLAYER_AXES. The number, and how far out the corner is, says how many in a hundred
official charts of about the same constant have less of it, or easier; the broken line is at 50. (Not the score against all
charts: from 15 on that is near 100 all around.) At each corner a few notes show what the word means. The colour of the
card is that of the axis it has most of.

The spectrum: time goes to the right, a column is as high as the moment is hard (强度, strain.py), and has the colour of
the axis that is hardest there; grey where none of the six stands out.
"""
import argparse
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import patterns
import strain
from c2s import RES, load_c2s
from fingers import perform
from play import fit, font
from rate import rate
from scores import PLAYER_AXES, shown

# In this order around the stone every two side by side stay apart for colour-blind readers as well (OKLab over 19), any two over 5.
COLORS = {'手指': (232, 118, 12), '交互': (30, 127, 224), '纵连': (224, 49, 79), '体力': (123, 69, 214), '手型': (224, 176, 0), '米粒': (18, 165, 190)}
INK, SOFT, LINE, WHITE, QUIET = (35, 31, 58), (104, 98, 128), (217, 213, 230), (255, 255, 255), (201, 197, 214)
WIDTH, FINE = 1080, 2
COLUMNS = 72         # of the spectrum
LEAST = 0.7          # strength (1 is ordinary) from which on a passage gives a column its colour: under it nothing stands out
GENERAL = {'Stamina': 0.45, 'chords': 0.45, 'holds': 0.6, 'Jacks': 0.8}   # what most stretches have a little of steps back behind what few have
TYPE, BESIDE = 20, 0.7   # a chart is of the type of the axis it has most of beside charts of its constant (relative) from here on; and of the second from this share of the first on
CORE = 0.2           # how far out a share of 0 is, so that a stone with low corners keeps a body
LIGHT = 235          # degrees the light on the stone comes from, clockwise from the right
# What an axis looks like, in keys: (from the left, width, from below, height) in sevenths of the picture; the last is a long note.
PICTURES = {
    '手指': ((0, 1.6, 0, .7), (1.8, 1.6, 1.4, .7), (3.6, 1.6, 2.8, .7), (5.4, 1.6, 4.2, .7), (3.6, 1.6, 5.6, .7)),
    '交互': ((.4, 2.4, 0, .7), (4.2, 2.4, 1.4, .7), (.4, 2.4, 2.8, .7), (4.2, 2.4, 4.2, .7), (.4, 2.4, 5.6, .7)),
    '纵连': ((2, 3, 0, .8), (2, 3, 1.25, .8), (2, 3, 2.5, .8), (2, 3, 3.75, .8), (2, 3, 5, .8), (2, 3, 6.25, .7)),
    '体力': ((0, 3, 0, .8), (4, 3, 0, .8), (1, 2, 1.8, .8), (4.6, 2, 1.8, .8), (0, 3, 3.6, .8), (4, 3, 3.6, .8), (1, 2, 5.4, .8), (4.6, 2, 5.4, .8)),
    '手型': ((.2, 2, 0, 6.4), (3.4, 1.6, 0, .7), (5.2, 1.6, 1.6, .7), (3.4, 1.6, 3.2, .7), (5.2, 1.6, 4.8, .7)),
    '米粒': ((0, .8, 0, .7), (1, .8, .9, .7), (2, .8, 1.8, .7), (3, .8, 2.7, .7), (4, .8, 3.6, .7), (5, .8, 4.5, .7), (6, .8, 5.4, .7))}


def mix(a, b, f): return tuple(round(p + (q - p) * f) for p, q in zip(a, b))


def spectrum(chart, perf, columns=COLUMNS):
    """[(level, axis or None)] of so many equal parts of the chart, from its first note to its last."""
    curve = strain.curve(chart, perf, 0.25)
    if not curve: return [(0.0, None)] * columns
    first, last = curve[0][0], curve[-1][0]
    part = lambda s: min(columns - 1, max(0, int((s - first) / max(1e-6, last - first) * columns)))
    high, most = [0.0] * columns, [dict.fromkeys(PLAYER_AXES, 0.0) for _ in range(columns)]
    for s, v in curve: high[part(s)] = max(high[part(s)], v['level'])
    of = {k: a for a, ks in PLAYER_AXES.items() for k in ks}
    for p in patterns.find(chart, perf):
        if p.kind not in of: continue
        x = p.strength * GENERAL.get(p.kind, 1)
        for i in range(part(chart.seconds(p.start)), part(chart.seconds(p.end)) + 1): most[i][of[p.kind]] = max(most[i][of[p.kind]], x)
    out = []
    for x, m in zip(high, most):
        a = max(m, key=m.get)
        out.append((x, a if m[a] >= LEAST else None))
    return out


def kind_of(marks):
    """The axes a chart is of the type of: one, two, or none if it has no more of any than others of its constant."""
    a, b = sorted(PLAYER_AXES, key=lambda k: -marks[k]['relative'])[:2]
    if marks[a]['relative'] < TYPE: return []
    return [a, b] if marks[b]['relative'] >= max(TYPE, BESIDE * marks[a]['relative']) else [a]


def part_of(mark):
    """0 to 1: the share of official charts of its constant that have less of it."""
    return min(0.99, max(0.01, mark['relative'] / 100 + 0.5))


def reach(share):
    """How far out a share is, of the whole way."""
    return CORE + (1 - CORE) * min(1.0, max(0.0, share))


def at(center, radius, k):
    turn = math.radians(60 * k - 90)
    return center[0] + radius * math.cos(turn), center[1] + radius * math.sin(turn)


def stone(g, center, size, values):
    """values: six of 0 to 1, from the top clockwise. g draws FINE times larger."""
    F = lambda ps: [(x * FINE, y * FINE) for x, y in ps]
    g.polygon(F([at(center, size, k) for k in range(6)]), WHITE, None)
    for ring in (0, 0.25, 0.75, 1): g.line(F([at(center, size * reach(ring), k % 6) for k in range(8)]), LINE, (3 if ring == 1 else 1) * FINE, joint='curve')
    for k in range(6): g.line(F([center, at(center, size, k)]), LINE, FINE)
    tips = [at(center, size * reach(v), k) for k, v in enumerate(values)]
    def dent(p, q, k):   # where the edge between two tips crosses the line half way between them
        mid = math.radians(60 * k - 60); ux, uy = math.cos(mid), math.sin(mid)
        ax, ay, bx, by = p[0] - center[0], p[1] - center[1], q[0] - center[0], q[1] - center[1]
        t = (ax * by - ay * bx) / ((by - ay) * ux - (bx - ax) * uy)
        return center[0] + ux * t, center[1] + uy * t
    dents = [dent(tips[k], tips[(k + 1) % 6], k) for k in range(6)]
    inner = lambda p, f: (center[0] + (p[0] - center[0]) * f, center[1] + (p[1] - center[1]) * f)
    def lit(c, turn, deep, base=0.0):   # a face that looks that way, in the light
        f = base + deep * math.cos(math.radians(turn - LIGHT))
        return mix(c, WHITE, f) if f > 0 else mix(c, INK, -f)
    outline = [p for k in range(6) for p in (tips[k], dents[k])]
    g.polygon(F([(x + 5, y + 12) for x, y in outline]), mix(LINE, SOFT, .18))
    for k, c in enumerate(COLORS.values()):
        for side, turn in ((dents[k - 1], 60 * k - 118), (dents[k], 60 * k - 62)):
            g.polygon(F([center, side, tips[k]]), lit(c, turn, .30))
            g.polygon(F([center, inner(side, .52), inner(tips[k], .52)]), lit(c, turn + 180, .16, .42))   # inside, the far wall is lit
    for p in outline: g.line(F([inner(p, .52), p]), WHITE, round(1.5 * FINE))
    table = [inner(p, .52) for p in outline]
    g.line(F(table + table[:2]), WHITE, 2 * FINE, joint='curve')
    g.line(F(outline + outline[:2]), WHITE, 3 * FINE, joint='curve')
    half = [at(center, size * reach(0.5), k) for k in range(6)]
    for p, q in zip(half, half[1:] + half[:1]):
        n = 2 * round(math.dist(p, q) / 16) + 1
        for i in range(0, n, 2):
            ends = F([(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f) for f in (i / n, (i + 1) / n)])
            g.line(ends, WHITE, 5 * FINE); g.line(ends, INK, round(2.2 * FINE))


def picture(g, x, y, size, axis):
    u = size / 7
    for a, w, b, h in PICTURES[axis]:
        long = h > 2
        g.rounded_rectangle([v * FINE for v in (x + a * u, y + size - (b + h) * u, x + (a + w) * u, y + size - b * u)], 3 * FINE, mix(COLORS[axis], WHITE, .55) if long else COLORS[axis])
        if long: g.rounded_rectangle([v * FINE for v in (x + a * u, y + size - .8 * u, x + (a + w) * u, y + size)], 3 * FINE, COLORS[axis])


def card(facts, title='', typeface=None, display=None):
    """facts: of facts_of(), or the same of a chart that is not here."""
    size = lambda n, path=typeface: font(n * FINE, path or typeface)[0]
    big, name, body, small, number = size(68, display), size(38), size(27), size(23), size(46, display)
    marks = facts['axes']; kinds = kind_of(marks)
    main = COLORS[kinds[0]] if kinds else SOFT
    height = 1420
    img = Image.new('RGB', (WIDTH * FINE, height * FINE), mix(main, WHITE, .82)); g = ImageDraw.Draw(img)
    def text(x, y, words, face, color=INK, anchor='ls'): g.text((x * FINE, y * FINE), words, color, face, anchor=anchor)
    wide = lambda words, face: face.getlength(words) / FINE
    # who it is
    text(56, 92, fit(title, name, (WIDTH - 112 - 300) * FINE), name)
    text(56, 138, facts['line'], body, SOFT)
    text(WIDTH - 56, 100, facts['constant'], size(66, display), INK, 'rs'); text(WIDTH - 56, 138, facts['said'], small, SOFT, 'rs')
    # what is hard in it
    text(56, 226, '＋'.join(kinds) + '谱' if kinds else '各项均衡', big, mix(main, INK, .35))
    center, r = (WIDTH / 2, 620), 285
    stone(g, center, r, [part_of(marks[a]) for a in PLAYER_AXES])
    for k, a in enumerate(PLAYER_AXES):
        x, y = at(center, r, k)
        side = (0, 1, 1, 0, -1, -1)[k]
        s = 66
        value = f'{100 * part_of(marks[a]):.0f}'
        w = s + 16 + max(wide(a, body), wide(value, number))
        left = x - w / 2 if not side else x + 30 if side > 0 else x - 30 - w
        top = y - s - 34 if k == 0 else y + 30 if k == 3 else y - s / 2
        picture(g, left, top, s, a)
        text(left + s + 16, top + 24, a, body, SOFT); text(left + s + 16, top + 66, value, number)
    # where
    top, tall, left, right = 1038, 150, 56, WIDTH - 56
    parts = facts['spectrum']; step = (right - left) / len(parts)
    lo = facts['level'] - 3.5; hi = max(facts['level'] + 1.2, max(v for v, _ in parts))
    for i, (v, a) in enumerate(parts):
        h = max(4, tall * (v - lo) / (hi - lo)) if v > 0 else 4
        g.rectangle([q * FINE for q in (left + i * step, top + tall - h, left + (i + 1) * step - 2.5, top + tall)], COLORS[a] if a else QUIET)
    text(left, top + tall + 32, '0:00', small, SOFT); text(right, top + tall + 32, f"{int(facts['seconds']) // 60}:{int(facts['seconds']) % 60:02}", small, SOFT, 'rs')
    for i, (a, b, words) in enumerate(facts['hard'][:1]):
        x = left + (a + b) / 2 / facts['seconds'] * (right - left)
        words = f'最难在 {int(a) // 60}:{int(a) % 60:02}，{words}'
        w = wide(words, small); tx = min(max(left + 70, x - w / 2), right - 70 - w)
        text(tx, top + tall + 32, words, small, INK)
        g.line([q * FINE for q in (left + a / facts['seconds'] * (right - left), top + tall + 6, left + b / facts['seconds'] * (right - left), top + tall + 6)], INK, 3 * FINE)
    # in words
    y = 1290
    for who, words in facts['tags']:
        text(56, y, who, small, SOFT); text(56 + 96, y, fit(words, body, (WIDTH - 56 - 152) * FINE), body); y += 44
    for i, words in enumerate(facts['foot']): text(56, height - 62 + 34 * i, words, small, SOFT)
    return img.resize((WIDTH, height), Image.Resampling.LANCZOS)


def facts_of(chart, perf):
    said = rate(chart, perf)
    seconds = max([chart.seconds(x.end) for x in perf.touches] + [1.0])
    named = lambda kinds: '、'.join(patterns.KINDS[k] for k in kinds)
    lo, hi = said['interval']['80']
    return {'axes': said['axes'], 'constant': shown(said['constant']), 'level': said['constant'], 'said': f'程序估的定数，多半在 {shown(lo)}～{shown(hi)}',
        'line': f"{len([x for x in perf.touches if x.kind != 'AIR'])} 键，{int(seconds) // 60}:{int(seconds) % 60:02}", 'spectrum': spectrum(chart, perf), 'seconds': seconds,
        'hard': [(chart.seconds(x['from'] * RES), chart.seconds(x['to'] * RES), named(x['kinds'][:3])) for x in said['hardest']],
        'tags': [('配置', named(said['tags']) or '没有特别突出的')], 'foot': ('六个角：比百分之几的同定数官方谱更多、更难，虚线是 50', '下面的柱子：越高越难，颜色是那一刻最突出的一类')}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('out', type=Path); ap.add_argument('chart', type=Path); ap.add_argument('--title'); ap.add_argument('--font'); ap.add_argument('--display', help='for the large words')
    a = ap.parse_args()
    chart = load_c2s(a.chart); perf = perform(chart)
    card(facts_of(chart, perf), a.chart.stem if a.title is None else a.title, a.font, a.display).save(a.out)


if __name__ == '__main__': main()
