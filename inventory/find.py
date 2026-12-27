"""Find candidate locations in the public snapshots. Standard library only."""
import argparse
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent


def matches(repo='', tag='', path=''):
    manifest = json.loads((ROOT / 'index.json').read_text())
    for source in manifest['sources']:
        if repo and source['repo'].casefold() != repo.casefold():
            continue
        data = json.loads((ROOT / source['index']).read_text())
        for name, spans in data['files']:
            if path.casefold() not in name.casefold():
                continue
            for first, last, tags in spans:
                if tag and tag not in tags:
                    continue
                yield dict(repo=data['repo'], path=name, tags=tags,
                           url=f"https://github.com/{manifest['owner']}/{data['repo']}"
                               f"/blob/{data['commit']}/{quote(name)}#L{first}-L{last}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='', help='Exact repository name')
    parser.add_argument('--tag', default='', help='One tag, such as derivation')
    parser.add_argument('--path', default='', help='Substring of a source path')
    for record in matches(**vars(parser.parse_args())):
        print(json.dumps(record))
