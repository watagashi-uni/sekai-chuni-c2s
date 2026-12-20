"""Turn the title column of docs/songs.md into links to the live C2S preview.

  python3 tools/preview.py          check the links
  python3 tools/preview.py --write  link newly added rows and refresh old links
"""
import argparse
import re
from urllib.parse import quote
from settings import NAME, ROOT

SITE = 'https://chuni-chart-rs.pages.dev/'
RAW = 'https://raw.githubusercontent.com/watagashi-uni/sekai-chuni-c2s/main/charts/'
LIST = ROOT / 'docs/songs.md'


def link(name, title):
    """Link the chart on main. Keep branch and file name visible in the Markdown."""
    if not NAME.fullmatch(name): raise ValueError(name)
    url = f'{SITE}?url={RAW}{name}.c2s&title={quote(title, safe="")}'
    return f'[{title}]({url})'


def linked(text):
    # Only change the first table. The playtest log has separate rows with IDs.
    lines = text.splitlines(keepends=True)
    first = next(i for i, line in enumerate(lines) if line.startswith('| --- | --- | ---: | --- |')) + 1
    names = set()
    for i in range(first, len(lines)):
        if not lines[i].startswith('| '): break
        key, title, rest = lines[i].split(' | ', 2)
        name = key.removeprefix('| `').removesuffix('`')
        if name in names: raise ValueError(f'Duplicate chart: {name}')
        names.add(name)
        existing = re.fullmatch(r'\[(.*)\]\(https?://[^ ]+\)', title)
        title = existing[1] if existing else title
        lines[i] = ' | '.join((key, link(name, title), rest))
    return ''.join(lines), names


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text = LIST.read_text(encoding='utf-8')
    updated, names = linked(text)
    if updated != text:
        if not args.write: parser.error('refresh links with tools/preview.py --write')
        LIST.write_text(updated, encoding='utf-8')
    print(f'{len(names)} preview links')
