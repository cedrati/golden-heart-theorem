"""Draws the banner. Python 3, no library.   python3 make_banner.py
The dots inside the heart are placed with the golden angle, 360 (1 - 1/phi) degrees, as the seeds of a sunflower."""
import math
PHI = (1 + 5 ** .5) / 2
W, H, CX, CY = 1280, 640, 640, 236


def inside(x, y, k=1.0):
    x, y = x / (150 * k), -(y - 8) / (150 * k) + .12
    return (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0


def mix(a, b, t):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(p + (q - p) * t) for p, q in zip(A, B))


def outline(k):
    pts = []
    for i in range(361):
        a = 2 * math.pi * i / 360
        lo, hi = 0, 320
        for _ in range(26):
            m = (lo + hi) / 2
            if inside(m * math.cos(a), m * math.sin(a), k): lo = m
            else: hi = m
        pts.append((CX + lo * math.cos(a), CY + lo * math.sin(a)))
    return "M" + "L".join("%.1f %.1f" % p for p in pts) + "z"


def braid(x0, x1, a, b, first):
    """two strands with n crossings; the over strand alternates"""
    n, amp, y0 = 5, 30, CY + 4
    step = (x1 - x0) / n
    out = []
    for i in range(n):
        xa, xb = x0 + i * step, x0 + (i + 1) * step
        m = (xa + xb) / 2
        up = "M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" % (xa, y0 - amp, m, y0 - amp, m, y0 + amp, xb, y0 + amp)
        dn = "M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" % (xa, y0 + amp, m, y0 + amp, m, y0 - amp, xb, y0 - amp)
        ca, cb = (a, b) if i % 2 == 0 else (b, a)
        out.append('<path d="%s" stroke="%s" stroke-width="8"/>' % (dn, cb))
        out.append('<path d="%s" stroke="#0b1020" stroke-width="20" stroke-linecap="butt"/><path d="%s" stroke="%s" stroke-width="8"/>' % (up, up, ca))
    return "".join(out)


def banner(name, title, l1, l2, knot, frac):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img"><title>%s</title><defs>' % (W, H, title),
         '<radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#1d2440"/><stop offset=".55" stop-color="#0f1530"/><stop offset="1" stop-color="#080b18"/></radialGradient>',
         '<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffcf5c" stop-opacity=".42"/><stop offset=".6" stop-color="#ffb52e" stop-opacity=".10"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></radialGradient>',
         '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1b8"/><stop offset=".45" stop-color="#f5c542"/><stop offset="1" stop-color="#c98a12"/></linearGradient>',
         '<linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff"/></linearGradient>',
         '<linearGradient id="fr" x1="1" x2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff"/></linearGradient>',
         '<mask id="ml"><rect x="0" y="0" width="640" height="640" fill="url(#fl)"/></mask><mask id="mr"><rect x="640" y="0" width="640" height="640" fill="url(#fr)"/></mask></defs>',
         '<rect width="%d" height="%d" rx="22" fill="url(#bg)"/>' % (W, H)]
    for i in range(1, 90):          # a quiet sky, also on the golden angle
        t = i * 2 * math.pi * (1 - 1 / PHI); r = 68 * math.sqrt(i) + 40
        x, y = CX + 1.25 * r * math.cos(t), CY + .8 * r * math.sin(t)
        if 14 < x < W - 14 and 14 < y < H - 14 and not (y > 440 and 170 < x < 1110):
            s.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#cfd8ff" opacity="%.2f"/>' % (x, y, 1.1 + (i % 3) * .5, .16 + .1 * (i % 4)))
    s.append('<g fill="none" stroke-linecap="round" mask="url(#ml)">' + braid(40, 520, "#7db7ff", "#3d7fe0", 0) + "</g>")
    s.append('<g fill="none" stroke-linecap="round" mask="url(#mr)">' + braid(760, 1240, "#ffb079", "#e8702a", 1) + "</g>")
    s.append('<circle cx="%d" cy="%d" r="300" fill="url(#glow)"/>' % (CX, CY))
    s.append('<path d="%s" fill="#0b1020"/>' % outline(1.10))
    n = 0
    for i in range(1, 2600):
        t = i * 2 * math.pi * (1 - 1 / PHI); r = 5.35 * math.sqrt(i)
        x, y = r * math.cos(t), r * math.sin(t) - 6
        if inside(x, y):
            k = min(1, r / 175); n += 1
            s.append('<circle cx="%.1f" cy="%.1f" r="%.2f" fill="%s"/>' % (CX + x, CY + y, 1.5 + 2.5 * k, mix("#fff3c4", "#dd9a1a", k)))
    s.append('<path d="%s" fill="none" stroke="url(#gold)" stroke-width="3.2" stroke-linejoin="round"/>' % outline(1.10))
    F = 'font-family="Georgia, \'Times New Roman\', serif" text-anchor="middle"'
    G = 'font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" text-anchor="middle"'
    s.append('<text x="230" y="318" font-size="19" fill="#9cc4ff" %s>%s</text><text x="1050" y="318" font-size="19" fill="#ffbd91" %s>%s</text>' % (G, knot, G, frac))
    s.append('<text x="640" y="508" font-size="66" fill="url(#gold)" letter-spacing="1" %s>%s</text>' % (F, title))
    s.append('<text x="640" y="554" font-size="23" fill="#e6eaf7" %s>%s</text><text x="640" y="590" font-size="18" fill="#9aa5c4" %s>%s</text></svg>' % (G, l1, G, l2))
    open(name, "w", encoding="utf-8").write("\n".join(s)); return n


if __name__ == "__main__":
    banner("banner.svg", "The Golden Heart Theorem", "Where a knot and a fraction share the same polynomial", "One theorem, infinite families, checked by Lean. The golden ratio is its simplest case.", "Jones polynomial of a knot", "quantum denominator of a fraction")
    banner("banner_fr.svg", "Le théorème du cœur d’or", "Quand un nœud et une fraction ont le même polynôme", "Un théorème, des familles infinies, vérifié par Lean. Le nombre d’or en est le cas le plus simple.", "polynôme de Jones d’un nœud", "dénominateur quantique d’une fraction")
