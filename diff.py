"""Report changed JSON Pointer paths. Run with --test for a smoke test."""
import json
import sys


def changes(a, b, path=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted(a.keys() | b.keys()):
            child = path + '/' + key.replace('~', '~0').replace('/', '~1')
            if key not in a or key not in b:
                yield ('added' if key in b else 'removed', child)
            else:
                yield from changes(a[key], b[key], child)
    elif isinstance(a, list) and isinstance(b, list):
        for i in range(max(len(a), len(b))):
            child = f'{path}/{i}'
            if i >= min(len(a), len(b)):
                yield ('added' if i >= len(a) else 'removed', child)
            else:
                yield from changes(a[i], b[i], child)
    elif type(a) is not type(b) or a != b:
        yield ('changed', path)


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        assert list(changes({'a/b': [True]}, {'a/b': [1, 2]})) == [
            ('changed', '/a~1b/0'), ('added', '/a~1b/1')]
        assert list(changes({'~': None}, {})) == [('removed', '/~0')]
        assert not list(changes([], []))
        print('OK')
    elif len(sys.argv) == 3:
        with open(sys.argv[1], encoding='utf8') as left, open(sys.argv[2], encoding='utf8') as right:
            for action, pointer in changes(json.load(left), json.load(right)):
                print(action, json.dumps(pointer))
    else:
        sys.exit('Usage: python diff.py BEFORE.json AFTER.json | --test')
