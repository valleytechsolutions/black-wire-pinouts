"""Generate searchable connector sheets and a listing-level diagram inventory."""
import argparse
import csv
import html
import io
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SHEETS = ROOT / 'docs/pin-sheets'
INDEX = ROOT / 'docs/PIN-SHEETS.md'
REPORT = ROOT / 'catalog/pinout-visibility.csv'


def text(value):
    # Escape characters that would alter the printed signal label in Markdown.
    clean = html.escape(' '.join(str(value).split()), quote=False)
    return re.sub(r'([\\|`*_\[\]~])', r'\\\1', clean)


def source(asset):
    path = asset['file']
    if not re.fullmatch(r'media/[a-f0-9]{64}\.[a-z0-9]+', path) or not (ROOT / 'library' / path).is_file():
        raise ValueError(f'Invalid source image {path}')
    link = f'[Open source drawing](../../library/{path})'
    url = asset.get('url', '')
    parts = urlsplit(url)
    if parts.scheme in ('http', 'https') and parts.hostname and not parts.username and not parts.password:
        escaped = quote(url, safe=':/?&=#%+@,;')
        link += f' · [Original source]({escaped})'
    return link


def sheet(board):
    data = board['pinConnectors']
    assets = {a['file']: a for a in board['assets']}
    title = text(board['brand']) + ' · ' + text(board['name'])
    groups = [(data['images'], data['connectors'])]
    groups += [([a['image']], a['connectors']) for a in data.get('alternatives', [])]
    lines = ['[All pin sheets](../PIN-SHEETS.md)', '', '# ' + title, '',
             f"{text(board['processor'])} · Revision {text(board['revision'])}", '',
             f"Transcribed {text(data['transcribed'])} · Review **{text(data['review'])}**", '',
             'Use these labels to search the connector views below. **Order** follows the transcript. '
             'Confirm physical numbering, orientation and revision against the drawing before wiring.']
    if data.get('pendingConnectors'):
        lines += ['', f"**Partial sheet** · Connectors pending review: {data['pendingConnectors']}"]
    for caveat in data.get('caveats', []):
        lines += ['', '> ' + text(caveat)]
    for index, (images, connectors) in enumerate(groups):
        if index:
            lines += ['', f'## Alternate view {index}', '',
                      'This view can repeat a connector or show another revision. Check its source separately.']
        refs = {a['file']: a['sha256'] for a in images}
        for connector in connectors:
            asset = assets[connector['image']]
            if refs[asset['file']] != asset['hash']:
                raise ValueError(f'Source mismatch in {title}')
            heading = '### ' if index else '## '
            lines += ['', heading + text(connector['name']), '', source(asset), '',
                      '| Order | Signal | Other labels and functions |', '| ---: | --- | --- |']
            for pin in connector['pins']:
                functions = ' · '.join(map(text, pin['functions']))
                lines.append(f"| {pin['position']} | {text(pin['label'])} | {functions} |")
    return '\n'.join(lines) + '\n'


def visibility(record, boards):
    # Match the source coverage audit for maker parts associated with a board.
    related = [record] + [boards[i] for i in record.get('boardIds', [])]
    local = {a['file']: a for r in related for a in r.get('assets', []) if a['type'] == 'pinout image'}
    online = {a['url'] for a in record.get('documentation', {}).get('resources', [])
              if a.get('kind') == 'connector-reference' and a.get('physicalPinout') is True
              and not a.get('file') and a.get('url', '').startswith('https://')}
    sizes = []
    other = 0
    for path, asset in local.items():
        if Path(path).suffix.lower() in ('.pdf', '.svg'):
            other += 1
        elif asset.get('width') and asset.get('height'):
            sizes.append(min(int(asset['width']), int(asset['height'])))
    status = 'local' if local else 'online only' if online else 'no map recorded'
    return [status, len(local), len(online), len(sizes), min(sizes, default=''),
            max(sizes, default=''), other, len(local) - other - len(sizes)]


def cell(value):
    s = ' '.join(str(value).split())
    return "'" + s if s.startswith(('=', '+', '-', '@')) else s


def generate(catalog):
    boards = {b['id']: b for b in catalog['boards']}
    pages = {}
    report = io.StringIO()
    writer = csv.writer(report, lineterminator='\n')
    writer.writerow(['kind', 'id', 'brand', 'model', 'text_sheet', 'physical_map', 'local_maps',
                     'online_maps', 'measured_rasters', 'min_short_edge_px', 'max_short_edge_px',
                     'pdf_or_svg', 'unknown_dimensions'])
    totals = Counter()
    index = []
    order = lambda b: (b['brand'].casefold(), b['name'].casefold(), b['id'])
    for kind, listings in [('board', catalog['boards']), ('maker', catalog['makerParts'])]:
        for record in sorted(listings, key=order):
            info = visibility(record, boards)
            totals[info[0]] += 1
            data = record.get('pinConnectors') if kind == 'board' else None
            writer.writerow([kind, cell(record['id']), cell(record['brand']), cell(record['name']),
                             'yes' if data else 'no', *info])
            if not data:
                continue
            key = record['id']
            if not re.fullmatch('[a-z0-9_-]+', key) or key not in boards:
                raise ValueError('Unexpected board ID')
            pages[SHEETS / (key + '.md')] = sheet(record)
            count = sum(len(c['pins']) for c in data['connectors'])
            index.append(f"| {text(record['brand'])} | [{text(record['name'])}](pin-sheets/{key}.md) "
                         f"| {count} | {text(data['review'])} |")
    pages[INDEX] = f"""# Searchable pin sheets

Search this index for a model, then open its sheet and use **Ctrl+F** or **⌘F** to find a signal.
These {len(index):,} sheets preserve the labels and order recorded in the board transcripts.
Counts exclude alternate views. Check the review notes and the matching source image before wiring.

## Diagram coverage

The [visibility inventory](../catalog/pinout-visibility.csv) covers {sum(totals.values()):,} board and maker listings.
{totals['local']:,} have a local map, {totals['online only']:,} have only an online map and
{totals['no map recorded']:,} have no physical map recorded. A maker listing can share a board drawing.
The pixel columns report the shortest edge of each local raster, summarized by minimum and maximum.
PDF and SVG files are counted separately. Pixel dimensions alone cannot establish label legibility.

## Boards by brand

| Brand | Board | Primary entries | Review |
| --- | --- | ---: | --- |
""" + '\n'.join(index) + '\n'
    pages[REPORT] = report.getvalue()
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Detect drift without changing files')
    args = parser.parse_args()
    pages = generate(json.loads((ROOT / 'library/catalog.json').read_bytes()))
    stale = set(SHEETS.glob('*.md')) - pages.keys()
    if stale:
        raise SystemExit('Review obsolete pin sheets: ' + ', '.join(sorted(p.name for p in stale)))
    if args.check:
        mismatch = [p.name for p, content in pages.items() if not p.is_file() or p.read_text('utf8') != content]
        if mismatch:
            raise SystemExit('Missing or stale files: ' + ', '.join(mismatch[:10]))
    else:
        SHEETS.mkdir(exist_ok=True)
        for path, content in pages.items():
            path.write_bytes(content.encode('utf8'))
    print(f'{len(pages)-2} pin sheets, index and visibility inventory')


if __name__ == '__main__':
    main()
