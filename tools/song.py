"""What the song scripts share. Each is run as

  build.py 0447_append

which hands it what sus_to_json makes of the song's .sus, and where to write the
chart: the draft, then the edits a person chose, each with its place.
"""
import sys
from math import cos, pi, sin
from c2s import Crush, Line, Long, Note, load_pjsk, save_c2s  # noqa: F401
from draft import draft, finish
from edit import Edit


def start(offset=0):
    """offset: measures the numbers below are ahead of PJSK's (the official c2s's count)."""
    source = load_pjsk(sys.argv[1])
    chart, _ = draft(source)
    return Edit(chart, offset, source)


def arc(x, y, rx, ry, a, b, n):
    """Points of an ellipse, from a to b half turns (0 right, 0.5 top), to draw with."""
    return [(x + rx * cos(pi * (a + (b - a) * i / n)), y + ry * sin(pi * (a + (b - a) * i / n))) for i in range(n + 1)]


# Figures of thin lines: x from the middle, y from 0 up to 1.
FIGURES = {1: [[(-.8, .8), (0, 1), (0, 0)], [(-.9, 0), (.9, 0)]],
           2: [arc(0, .7, 1, .3, 1, 0, 8) + [(.75, .5), (-1, 0), (1.1, 0)]],
           3: [arc(0, .76, .9, .24, .9, -.5, 8), arc(0, .27, 1, .27, .5, -.9, 8)],
           9: [arc(0, .7, 1, .3, 0, 2, 16), [(1, .7), (.9, .37), (.35, 0)]]}


def write(e, m, high, lines, x=0, wide=1, color='BLK'):
    """Draws lines of (x, y) on a note held at m, `high` measures tall."""
    for line in lines: e.draw(*((m + high * b, x + wide * a) for a, b in line), color=color)


def save(e, music, level):
    save_c2s(finish(e.source, e.c), sys.argv[2], music, level=level)
