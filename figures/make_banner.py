"""Draws the banner, a pencil drawing without words. Python 3, no library.   python3 make_banner.py
The dots inside the heart are placed with the golden angle, 360 (1 - 1/phi) degrees, as the seeds of a sunflower."""
import math, random
PHI = (1 + 5 ** .5) / 2
W, H, CX, CY, Z = 1280, 560, 640, 268, 1.28
PAPER, INK = "#fbfaf7", "#1d1c1b"
R = random.Random(11)


def inside(x, y, k=1.0):
    x, y = x / (150 * Z * k), -(y - 8 * Z) / (150 * Z * k) + .12
    return (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0


def outline(k, n=220):
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * i / n + math.pi / 2
        lo, hi = 0, 420
        for _ in range(24):
            m = (lo + hi) / 2
            if inside(m * math.cos(a), m * math.sin(a), k): lo = m
            else: hi = m
        pts.append((CX + lo * math.cos(a), CY + lo * math.sin(a)))
    return pts


def wob(pts, amp):
    """a hand never draws the same line twice: slow noise along the line"""
    f, g = [R.uniform(.5, 2.2) for _ in range(3)], [R.uniform(0, 6.3) for _ in range(6)]
    return [(x + amp * sum(math.sin(f[k] * i * 6.3 / max(1, len(pts) - 1) + g[k]) for k in range(3)) / 1.7,
             y + amp * sum(math.cos(f[k] * i * 6.3 / max(1, len(pts) - 1) + g[k + 3]) for k in range(3)) / 1.7) for i, (x, y) in enumerate(pts)]


def pen(pts, w=1.6, passes=2, amp=1.6, op=.8):
    return "".join('<path d="M%s" stroke-width="%.2f" opacity="%.2f"/>' % ("L".join("%.1f %.1f" % p for p in wob(pts, amp)), w * R.uniform(.8, 1.2), min(1, op * R.uniform(.8, 1.08))) for _ in range(passes))


def dot(x, y, r, dark):
    n, a0 = 9, R.uniform(0, 6.3)
    p = "L".join("%.1f %.1f" % (x + r * R.uniform(.8, 1.12) * math.cos(a0 + 7.2 * i / n), y + r * R.uniform(.8, 1.12) * math.sin(a0 + 7.2 * i / n)) for i in range(n + 1))
    return '<path d="M%s" stroke-width="1.2" fill="%s" fill-opacity="%.2f" opacity="%.2f"/>' % (p, INK, dark ** 1.3, .45 + .55 * dark)


def ribbon(mid, under, h=11.5):
    up, dn, s = [], [], ""
    for i, (x, y) in enumerate(mid):
        a, b = mid[max(0, i - 1)], mid[min(len(mid) - 1, i + 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
        up.append((x + h * nx, y + h * ny)); dn.append((x - h * nx, y - h * ny))
    s += '<path d="M%sz" fill="%s" stroke="none"/>' % ("L".join("%.1f %.1f" % p for p in up + dn[::-1]), PAPER)
    n = len(mid)
    for i in range(0, n - 2):       # hatching: dark where the ribbon goes under
        c = 1 - abs(2 * i / n - 1)                       # 1 at the crossing, 0 at the crests
        t = max(0, c - .30) / .70 if under else .16 + .30 * (1 - c)
        if t < .40 and i % 2: continue
        if t < .02: continue
        q = .34 + .66 * t; u, d = up[i], dn[min(n - 1, i + 2)]
        e = (u[0] + (d[0] - u[0]) * q, u[1] + (d[1] - u[1]) * q)
        s += '<path d="M%.1f %.1fL%.1f %.1f" stroke-width="%.2f" opacity="%.2f"/>' % (u[0], u[1], e[0], e[1], 1 + .7 * t, .30 + .62 * t * R.uniform(.75, 1.1))
    return s + pen(up, 2.3, 2, .9, .95) + pen(dn, 1.9, 2, .9, .85)


def braid(x0, x1, sign):
    n, y0, amp, N = 5, CY + 4, 42, 260
    A = [(x0 + (x1 - x0) * i / N, y0 + sign * amp * math.cos(math.pi * n * i / N)) for i in range(N + 1)]
    B = [(x, 2 * y0 - y) for x, y in A]
    s = ""
    for k in range(n):
        i, j = round(N * k / n), round(N * (k + 1) / n) + 1
        a, b = (A, B) if k % 2 == 0 else (B, A)
        s += ribbon(b[i:j], True) + ribbon(a[i:j], False)
    return s


def banner(name):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img"><title>A pencil drawing: a heart crossed by a braid</title><defs>'
         '<filter id="grain" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="5" result="n"/>'
         '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.9 2.35" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'
         '<filter id="paper" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3" seed="2"/>'
         '<feColorMatrix type="matrix" values="0 0 0 0 .3  0 0 0 0 .3  0 0 0 0 .3  0 0 0 .16 -.045"/></filter>'
         '<clipPath id="r"><rect width="%d" height="%d" rx="18"/></clipPath></defs><g clip-path="url(#r)"><rect width="%d" height="%d" fill="%s"/><rect width="%d" height="%d" filter="url(#paper)"/>' % (W, H, W, H, W, H, PAPER, W, H),
         '<g fill="none" stroke="%s" stroke-linecap="round" stroke-linejoin="round" filter="url(#grain)">' % INK]
    # construction lines: axes, circles, golden spiral
    s.append(pen([(14 + i * 12.5, CY + 4) for i in range(101)], .9, 1, 1, .36)); s.append(pen([(CX, 14 + i * 5.3) for i in range(101)], .9, 1, 1, .36))
    for r in (235, 235 / PHI): s.append(pen([(CX + r * math.cos(i / 20), CY + r * math.sin(i / 20)) for i in range(130)], .9, 2, 1.8, .30))
    s.append(pen([(CX + 5 * PHI ** (i / 25) * math.cos(-i / 25 * math.pi / 2), CY + 5 * PHI ** (i / 25) * math.sin(-i / 25 * math.pi / 2)) for i in range(0, 262)], 1.1, 2, .9, .42))
    s.append(braid(-34, 474, 1)); s.append(braid(806, 1314, 1))
    O = outline(1.10)
    for i in range(46):             # shadow of the heart on the paper
        x = CX - 120 + i * 9.5; y = CY + 262 - .0011 * (x - CX - 90) ** 2
        s.append(pen([(x - 30, y - 7), (x + 22, y + 9)], 1.5, 1, 1.5, .42 * math.exp(-((x - CX - 90) / 150) ** 2)))
    s.append('<path d="M%sz" fill="%s" stroke="none"/>' % ("L".join("%.1f %.1f" % p for p in O), PAPER))
    for ang, lim, op in ((.62, 20, .34), (.62, 95, .40), (1.05, 120, .42)):     # volume: three layers of hatching, darker to the lower right
        ca, sa = math.cos(ang), math.sin(ang)
        for i in range(-70, 71):
            run = []
            for j in range(-90, 91):
                x, y = -sa * i * 5 + ca * j * 3.6, ca * i * 5 + sa * j * 3.6
                if inside(x, y, 1.07) and x * .74 + y * .67 > lim * Z + R.uniform(-26, 26): run.append((CX + x, CY + y))
            if len(run) > 4: s.append(pen([run[0], run[len(run) // 2], run[-1]], 1.25, 1, 1.6, op))
    for i in range(1, 3200):
        t = i * 2 * math.pi * (1 - 1 / PHI); r = 7.3 * math.sqrt(i); x, y = r * math.cos(t), r * math.sin(t) - 8
        if inside(x, y):
            light = math.exp(-(((x + 82) / 95) ** 2 + ((y + 88) / 80) ** 2))        # one lamp, upper left
            s.append(dot(CX + x, CY + y, 2.1 + 2.9 * min(1, r / 230), max(.10, min(1, .92 - .95 * light + R.uniform(-.09, .09)))))
    s.append(pen(O, 2.6, 4, 2.6, .95)); O = O[60:] + O[1:61]            # start on the left, so that the lower right arc is in one piece
    s.append(pen([p for p in O if (p[0] - CX) * .7 + (p[1] - CY) * .7 > 30], 4.6, 2, 1.2, .9))
    s.append("</g></g></svg>")
    open(name, "w", encoding="utf-8").write("\n".join(s))


if __name__ == "__main__":
    banner("banner.svg")
