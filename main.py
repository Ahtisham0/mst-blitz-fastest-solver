import os

# Fast exact MST solver (Kruskal) for the make.fun MST Blitz bounty.
# Reads the single graph in /input, writes the MST total weight to /output.
# Input: n m, then m lines "u v w" (0-based, 0 <= w < 2**62).
# Output: exact MST total weight as a full integer, or -1 if disconnected.
# Everything lives inside main() so the hot loop uses fast locals.


def main():
    _in = os.listdir('/input')[0]
    _out = _in[:-3] + '.out' if _in.endswith('.in') else _in + '.out'
    with open('/input/' + _in, 'rb') as _f:
        _data = _f.read()

    # One C-speed pass: split bytes, convert all numbers at once.
    _vals = list(map(int, _data.split()))
    _n = _vals[0]
    # Flat layout: n, m, then (u, v, w) triples. Build (weight, u, v)
    # tuples so a plain list.sort() orders edges by weight, no key fn.
    _edges = list(zip(_vals[4::3], _vals[2::3], _vals[3::3]))
    _edges.sort()

    # Iterative union-find: path halving + union by size, no function
    # calls in the hot loop. Stops as soon as n-1 edges are taken.
    _parent = list(range(_n))
    _size = [1] * _n
    _total = 0
    _taken = 0
    _need = _n - 1
    if _need:
        for _w, _u, _v in _edges:
            _a = _u
            while _parent[_a] != _a:
                _parent[_a] = _parent[_parent[_a]]
                _a = _parent[_a]
            _b = _v
            while _parent[_b] != _b:
                _parent[_b] = _parent[_parent[_b]]
                _b = _parent[_b]
            if _a != _b:
                if _size[_a] < _size[_b]:
                    _a, _b = _b, _a
                _parent[_b] = _a
                _size[_a] += _size[_b]
                _total += _w
                _taken += 1
                if _taken == _need:
                    break

    os.makedirs('/output', exist_ok=True)
    with open('/output/' + _out, 'w') as _f:
        _f.write(str(_total if _taken == _need else -1) + '\n')


main()
