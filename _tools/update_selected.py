"""Refresh selected imported Wiki guides while preserving unrelated migration imports.

Only this Wiki checkout is written. Source/site must be clean. Review and push
the resulting commit separately; this helper never publishes anything.
"""
import argparse
import hashlib
import json
from pathlib import Path

import build


def section(text, start, end):
    first = text.index(start)
    return first, text.index(end, first)


def update_pops(page, original, generated):
    if page == 'PS1-Reference':
        start, end = '### POPS UDPFS with BDM-UDPFS Assault', '\n## 6.'
    elif page == 'PS1-Games':
        start, end = '<a name="pops-udpfs"></a>', '<a name="bdma"></a>'
        original = original.replace('UDPFS and UDPBD**. Ordinary device pages merge Ember folders with their POPSTARTER rows; the two\nUDP network pages are Ember-only.', 'UDPFS and UDPBD**. UDPFS Files merges Ember folders with uppercase POPSTARTER VCD rows.\nUDPBD and UDPFS IMG remain Ember-only.')
    elif page == 'Troubleshooting':
        start, end = '**i UDPFS / UDPBD are Ember-only PS1 pages**', '**i Favorites always has four views**'
        if start not in original:
            start = '**i POPS UDPFS launch preparation**'
        generated = generated.replace('**i POPS UDPFS launch preparation**', start)
    elif page == 'Project-Overview':
        return original.replace('or a locked PS2/PS1 list. UDPFS and UDPBD\n  currently enumerate Ember;', 'or a locked PS2/PS1 list. UDPFS Files lists Ember and uppercase VCDs;\n  UDPBD and UDPFS IMG remain Ember-only;')
    else:
        raise ValueError(f'No scoped POPS update for {page}')
    first, last = section(original, start, end)
    new_first, new_last = section(generated, start, end)
    result = original[:first] + generated[new_first:new_last] + original[last:]
    return result.replace('**i UDPFS / UDPBD are Ember-only PS1 pages**', '**i POPS UDPFS launch preparation**')


def update_favorites(page, original, generated):
    if page == 'Favorites':
        ranges = [
            ('Favorites keeps its own independent L3 ring.', '\n1. '),
            ('**Where you leave it is where you come back**', '**Covers in All in One keep their own shape**'),
        ]
    elif page == 'Troubleshooting':
        ranges = [('Press L3 on Favorites to cycle', '\n\n')]
    else:
        raise ValueError(f'No scoped Favorites update for {page}')
    for start, end in ranges:
        first, last = section(original, start, end)
        new_first, new_last = section(generated, start, end)
        original = original[:first] + generated[new_first:new_last] + original[last:]
    return original


def update_favorites_storage(page, original, generated):
    if page != 'Favorites':
        raise ValueError(f'No scoped Favorites storage update for {page}')
    start, end = '<a name="persistence"></a>', '<a name="device-settings"></a>'
    first, last = section(original, start, end)
    new_first, new_last = section(generated, start, end)
    return original[:first] + generated[new_first:new_last] + original[last:]


def update_vmc(page, original, generated):
    if page == 'Virtual-Memory-Cards':
        ranges = [
            ('<a name="automatic-creation"></a>', '<a name="configure-vmc-screen"></a>'),
            ('<a name="failed-format-retry"></a>', '<a name="access-errors"></a>'),
        ]
        for start, end in ranges:
            new_first, new_last = section(generated, start, end)
            if start in original:
                first, last = section(original, start, end)
            else:
                first = last = original.index(end)
            original = original[:first] + generated[new_first:new_last] + original[last:]
        return original
    if page == 'Settings':
        marker = '| Create VMC on First Launch |'
        first = original.index(marker)
        last = original.index('\n', first)
        new_first = generated.index(marker)
        new_last = generated.index('\n', new_first)
        return original[:first] + generated[new_first:new_last] + original[last:]
    if page == 'Troubleshooting':
        start, end = '<a name="vmc-errors"></a>', '<a name="report-details"></a>'
        first, last = section(original, start, end)
        new_first, new_last = section(generated, start, end)
        return original[:first] + generated[new_first:new_last] + original[last:]
    raise ValueError(f'No scoped VMC update for {page}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--site', required=True, type=Path)
    parser.add_argument('--pages', required=True, nargs='+')
    scopes = parser.add_mutually_exclusive_group()
    scopes.add_argument('--pops-only', action='store_true', help='Preserve content outside the POPS sections and retain its original source pins')
    scopes.add_argument('--favorites-only', action='store_true', help='Update only Favorites view/remembered-shelf guidance and retain other imported content')
    scopes.add_argument('--favorites-storage-only', action='store_true', help='Update only Favorites persistence and staged recovery guidance')
    scopes.add_argument('--vmc-only', action='store_true', help='Update only automatic VMC, failed-format retry and VMC troubleshooting sections')
    args = parser.parse_args()
    source, site = args.source.resolve(), args.site.resolve()
    for path in (source, site):
        if path == build.ROOT or path in build.ROOT.parents or build.ROOT in path.parents:
            raise ValueError('Source/site must be outside the wiki checkout')
        if build.git(path, 'status', '--porcelain'):
            raise ValueError(f'Source checkout is dirty: {path}')
    source_sha = build.git(source, 'rev-parse', 'HEAD')
    site_sha = build.git(site, 'rev-parse', 'HEAD')
    manifest_path = build.ROOT / '_tools/manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    before = {p.stem: p.read_text(encoding='utf-8') for p in build.ROOT.glob('*.md')}
    pages = dict(before)
    selected = sorted(set(args.pages))
    for page in selected:
        entry = manifest['pages'][page]
        kind, origin = entry['kind'], entry['path']
        if kind == 'site':
            text = build.convert_site(site / origin, source_sha)
            sha = site_sha
            if page in build.PAIRS:
                detail, title = build.DOCS[build.PAIRS[page]]
                text += '\n**Detailed reference:** ' + build.link(title, detail) + '.\n'
        elif kind == 'source':
            text = build.convert_doc(source / origin, origin, source_sha)
            sha = source_sha
            partners = [guide for guide, doc in build.PAIRS.items() if doc == origin]
            if partners:
                text += '\n**Related guide:** ' + ' · '.join(build.link(p.replace('-', ' '), p) for p in partners) + '.\n'
        else:
            raise ValueError(f'{page} is not an imported guide; update its generator instead')
        text += f'\n---\n\nSource: [{origin} @ {sha[:12]}]({build.source_url(kind, origin, sha)}).\n'
        if kind == 'site':
            text += f'[Read on the documentation website]({build.SITE}{origin}).\n'
        if args.pops_only or args.favorites_only or args.favorites_storage_only or args.vmc_only:
            if args.pops_only:
                text = update_pops(page, before[page], text)
                label, reference, key = 'POPS UDPFS', 'docs/VCD.md', 'pops_update'
            elif args.favorites_only:
                text = update_favorites(page, before[page], text)
                label, reference, key = 'Favorites', 'src/core/config.cpp', 'favorites_update'
            elif args.favorites_storage_only:
                text = update_favorites_storage(page, before[page], text)
                label, reference, key = 'Favorites storage', 'docs/FAVORITES-STORAGE.md', 'favorites_storage_update'
            else:
                text = update_vmc(page, before[page], text)
                label, reference, key = 'VMC safety', 'docs/AUTOMATIC-VMC.md', 'vmc_update'
            footer = f'\n{label} section update: [C++ source @ {source_sha[:12]}]({build.REPO}/blob/{source_sha}/{reference}) and [Pages @ {site_sha[:12]}]({build.REPO}/tree/{site_sha}). Other content retains its imported source reference above.\n'
            # Replace the prior scoped footer on repeated updates.
            marker = f'\n{label} section update:'
            if marker in text:
                first = text.index(marker)
                last = text.find('\n', first + 1)
                text = text[:first] + (text[last:] if last >= 0 else '')
            text = text.rstrip() + '\n' + footer
            entry[key] = {'source_commit': source_sha, 'site_commit': site_sha}
        else:
            entry['commit'] = sha
        pages[page] = text
        entry['sha256'] = hashlib.sha256(text.encode()).hexdigest()
    manifest['pages']['Wiki-Maintenance']['sha256'] = hashlib.sha256(before['Wiki-Maintenance'].encode()).hexdigest()
    checked = build.validate(pages)
    for path, expected in ((source, source_sha), (site, site_sha)):
        if build.git(path, 'rev-parse', 'HEAD') != expected or build.git(path, 'status', '--porcelain'):
            raise ValueError(f'Source checkout changed during generation: {path}')
    for page in selected:
        (build.ROOT / (page + '.md')).write_text(pages[page], encoding='utf-8', newline='\n')
    # Keep the original complete-import pins. Per-page origins and this partial
    # update record describe the mixed snapshot without relabelling older pages.
    manifest['internal_links_checked'] = checked
    update = {
        'source_commit': source_sha, 'site_commit': site_sha, 'pages': selected,
        'scope': 'pops-sections' if args.pops_only else 'favorites-sections' if args.favorites_only else 'favorites-storage-sections' if args.favorites_storage_only else 'vmc-sections' if args.vmc_only else 'complete-pages',
    }
    history = manifest.setdefault('partial_updates', [])
    if not history or history[-1] != update:
        history.append(update)
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8', newline='\n')
    for page, text in before.items():
        if page not in selected:
            assert (build.ROOT / (page + '.md')).read_text(encoding='utf-8') == text, page
    print(f'Updated {len(selected)} guides; preserved {len(before) - len(selected)} other pages; checked {checked} internal links/anchors')


if __name__ == '__main__':
    main()
