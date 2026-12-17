import os

def pad(rows):
    R = len(rows); C = len(rows[0]); W = C + 2
    g = bytearray(b'#') * ((R + 2) * W)
    for i, r in enumerate(rows):
        g[(i + 1) * W + 1:(i + 1) * W + 1 + C] = r
    return g, W, g.find(83), g.find(69)

def level(rows):
    g, W, s, e = pad(rows)
    g[s] = 35
    front = [s]; d = 0
    while front:
        nxt = []; ap = nxt.append; d += 1
        for c in front:
            n = c - 1
            if g[n] != 35:
                if n == e: return d
                g[n] = 35; ap(n)
            n = c + 1
            if g[n] != 35:
                if n == e: return d
                g[n] = 35; ap(n)
            n = c - W
            if g[n] != 35:
                if n == e: return d
                g[n] = 35; ap(n)
            n = c + W
            if g[n] != 35:
                if n == e: return d
                g[n] = 35; ap(n)
        front = nxt
    return -1

TAB01 = bytes(48 if i == 35 else 49 for i in range(256))

def bitset(rows, cap):
    g, W, s, e = pad(rows)
    rem = int(g.translate(TAB01)[::-1], 2)
    ebit = 1 << e; front = 1 << s; rem ^= front; d = 0
    while front:
        d += 1
        if d > cap: return None
        front = ((front << 1) | (front >> 1) | (front << W) | (front >> W)) & rem
        if front & ebit: return d
        rem ^= front
    return -1

def probe(rows, limit=4000):
    g, W, s, e = pad(rows)
    g[e] = 35
    front = [e]; seen = 1; d = 0
    while front:
        nxt = []; ap = nxt.append; d += 1
        for c in front:
            for n in (c - 1, c + 1, c - W, c + W):
                if g[n] != 35:
                    if n == s: return d
                    g[n] = 35; ap(n); seen += 1
                    if seen > limit: return None
        front = nxt
    return -1

def solve(rows):
    R = len(rows); C = len(rows[0]); N = R * C
    if N < 20000:
        return level(rows)
    walls = sum(r.count(35) for r in rows)
    if walls * 10 < N * 3:
        joined = b''.join(rows)
        sp = joined.find(83); ep = joined.find(69)
        dist = abs(sp // C - ep // C) + abs(sp % C - ep % C)
        if dist >= 80:
            ans = bitset(rows, dist + dist // 2 + 20)
            if ans is not None:
                return ans
        return level(rows)
    ans = probe(rows)
    return ans if ans is not None else level(rows)

def main():
    name = os.listdir('/input')[0]
    data = open('/input/' + name, 'rb').read()
    out = []
    for chunk in data.strip(b'\n').split(b'\n\n'):
        out.append(str(solve(chunk.split(b'\n'))))
    os.makedirs('/output', exist_ok=True)
    open('/output/' + name[:-3] + '.out', 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
