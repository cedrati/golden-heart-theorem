"""Draws the figures (SVG), in English and in French. Python 3, no library.   python3 make_figures.py"""
INK, SOFT, LINE, BG = "#1f2a36", "#5b6876", "#d9dee4", "#ffffff"
BLUE, ORANGE, GREEN, RED = "#2563a8", "#d4691e", "#2f8557", "#b3372f"
TINT = {BLUE: "#e4eef8", ORANGE: "#fbeadd", GREEN: "#e2f1e8", RED: "#f8e3e1", SOFT: "#eef1f4"}
FONT = 'font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"'


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.b = w, h, []
        self.title = title
    def add(self, s):
        self.b.append(s)
    def text(self, x, y, s, size=17, fill=INK, anchor="middle", weight=400, extra=""):
        self.add('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s" %s>%s</text>'
                 % (x, y, size, fill, anchor, weight, extra, s))
    def rect(self, x, y, w, h, fill="none", stroke="none", r=8, sw=1.5, extra=""):
        self.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>'
                 % (x, y, w, h, r, fill, stroke, sw, extra))
    def path(self, d, stroke=INK, sw=2, fill="none", extra=""):
        self.add('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" %s/>'
                 % (d, fill, stroke, sw, extra))
    def line(self, x1, y1, x2, y2, stroke=INK, sw=2, extra=""):
        self.path("M%.1f %.1fL%.1f %.1f" % (x1, y1, x2, y2), stroke, sw, "none", extra)
    def save(self, name):
        heads = "".join('<marker id="a%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.6" markerHeight="4.6" '
                        'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker>' % (c[1:], c)
                        for c in (INK, SOFT, BLUE, ORANGE, GREEN, RED))
        with open(name, "w", encoding="utf-8") as f:
            f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" %s><title>%s</title><defs>%s</defs>'
                    % (self.w, self.h, FONT, self.title, heads))
            f.write('<rect width="%d" height="%d" rx="14" fill="%s"/>' % (self.w, self.h, BG) + "\n".join(self.b) + "</svg>\n")


def arrow(c):
    return 'marker-end="url(#a%s)"' % c[1:]



GOLD = "#b7860b"
TINT[GOLD] = "#fbf1d3"


def heart_path(cx, cy, w, h):
    return ("M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f "
            "C%.1f %.1f %.1f %.1f %.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1fz") % (
        cx, cy + h * .52, cx - w * .30, cy + h * .30, cx - w * .52, cy + h * .08, cx - w * .52, cy - h * .16,
        cx - w * .52, cy - h * .56, cx - w * .10, cy - h * .60, cx, cy - h * .26,
        cx + w * .10, cy - h * .60, cx + w * .52, cy - h * .56, cx + w * .52, cy - h * .16,
        cx + w * .52, cy + h * .08, cx + w * .30, cy + h * .30, cx, cy + h * .52)


# ---------------------------------------------------------------- 1. the heart and its two flanks
def heart(L, name):
    s = Svg(960, 640, L["h_title"])
    s.text(480, 42, L["h_title"], 24, weight=650)
    s.text(480, 70, L["h_sub"], 16, SOFT)
    s.path(heart_path(480, 226, 330, 260), GOLD, 2.4, TINT[GOLD])
    for y, col, a, b, c, lab in ((172, BLUE, "2, 1", "x+2, 1, x", "3", L["h_knot"]),
                                 (252, ORANGE, "2, 1", "x, x+4", "3", L["h_frac"])):
        s.text(118, y + 6, lab, 17, col, "middle", 650)
        s.rect(210, y - 24, 100, 48, "#ffffff", col); s.text(260, y + 7, a, 20, INK, weight=600)
        s.rect(390, y - 24, 180, 48, "#ffffff", col, sw=2.4); s.text(480, y + 7, b, 20, col, weight=700)
        s.rect(650, y - 24, 100, 48, "#ffffff", col); s.text(700, y + 7, c, 20, INK, weight=600)
    s.text(260, 322, L["h_left"], 16, SOFT); s.text(700, 322, L["h_right"], 16, SOFT)
    s.text(480, 304, L["h_core"], 16, GOLD, weight=650)
    s.path("M260 336C330 392 630 392 696 340", GREEN, 2.6, extra=arrow(GREEN) + ' marker-start="url(#a%s)"' % GREEN[1:])
    s.text(480, 402, L["h_mirror"], 16, GREEN, weight=600)
    s.line(60, 426, 900, 426, LINE, 1.5)
    s.text(480, 456, L["h_ex"], 17, weight=600)
    co = [1, 3, 6, 9, 12, 14, 14, 12, 9, 5, 3, 1]
    for x0, col, lab in ((90, BLUE, L["h_j"]), (552, ORANGE, L["h_s"])):
        for i, v in enumerate(co):
            s.rect(x0 + 27 * i, 580 - 6.4 * v, 22, 6.4 * v, TINT[col], col, 3)
        s.text(x0 + 159, 606, lab, 16, INK, weight=600)
    s.text(480, 545, "=", 36, INK, weight=700)
    s.text(480, 628, L["h_co"], 14, SOFT)
    s.save(name)


# ---------------------------------------------------------------- 2. the fractional translation
def shift(L, name):
    s = Svg(960, 470, L["s_title"])
    s.text(480, 42, L["s_title"], 24, weight=650)
    s.text(480, 70, L["s_sub"], 16, SOFT)
    X = lambda v: 150 + 330 * v
    def ruler(y):
        s.line(90, y, 870, y, SOFT, 1.8)
        for k in range(3):
            s.line(X(k), y - 9, X(k), y + 9, SOFT, 1.8); s.text(X(k), y + 32, str(k), 17, SOFT)
    y = 176; ruler(y)
    for k in range(2):
        s.path("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" % (X(k) + 4, y - 14, X(k) + 90, y - 74, X(k + 1) - 90, y - 74, X(k + 1) - 4, y - 14), SOFT, 2.4, extra=arrow(SOFT))
    s.text(480, y - 76, L["s_int"], 17, SOFT, weight=600)
    y = 340; ruler(y)
    for v, t in ((1 / 3, "1/3"), (2 / 3, "2/3"), (4 / 3, "4/3"), (5 / 3, "5/3")):
        s.add('<circle cx="%.1f" cy="%.1f" r="6.5" fill="%s"/>' % (X(v), y, GOLD)); s.text(X(v), y + 32, t, 17, GOLD, weight=650)
    for v in (1 / 3, 4 / 3):
        s.path("M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" % (X(v) + 3, y - 14, X(v) + 25, y - 56, X(v + 1 / 3) - 25, y - 56, X(v + 1 / 3) - 3, y - 14), GOLD, 3, extra=arrow("#d4691e"))
    s.text(480, y - 78, L["s_frac"], 17, GOLD, weight=650)
    s.text(480, 414, L["s_foot"], 16)
    s.text(480, 442, L["s_foot2"], 16, SOFT)
    s.save(name)


# ---------------------------------------------------------------- 3. how the flanks are built
def nest(L, name):
    s = Svg(960, 560, L["n_title"])
    s.text(480, 42, L["n_title"], 24, weight=650)
    s.text(480, 70, L["n_sub"], 16, SOFT)
    def node(x, y, frac, exp, fl, col, w=196):
        s.rect(x - w / 2, y - 40, w, 80, TINT[col], col)
        s.text(x, y - 13, frac, 19, INK, weight=700); s.text(x, y + 9, exp, 15, SOFT); s.text(x, y + 30, fl, 15, col, weight=600)
    root = (480, 140)
    kids = [(150, "6/1", "6", "18"), (370, "3/−1", "−3", "9"), (590, "3/1", "3", "9"), (810, "9/1", "9", "27")]
    for x, *_ in kids: s.line(480, 180, x, 232, LINE, 2.2)
    node(480, 140, "1/0", L["n_start"], L["n_num"] % "3", GOLD)
    for x, f, e, n in kids: node(x, 272, f, e, L["n_num"] % n, GREEN)
    sub = [(150, 370, "8/−3", "−(3 − 1/3)", "24"), (370, 370, "10/−3", "−(3 + 1/3)", "30"), (590, 590, "8/3", "3 − 1/3", "24"), (810, 590, "10/3", "3 + 1/3", "30")]
    for x, px, f, e, n in sub:
        s.line(px, 312, x, 366, LINE, 2.2)
    for x, px, f, e, n in sub: node(x, 406, f, e, L["n_num"] % n, BLUE)
    s.text(480, 484, L["n_foot"], 16)
    s.text(480, 512, L["n_bad"], 16, RED, weight=600)
    s.text(480, 540, L["n_note"], 14, SOFT)
    s.save(name)


# ---------------------------------------------------------------- 4. where the golden ratio sits
def chart(L, name):
    s = Svg(960, 430, L["m_title"])
    s.text(480, 42, L["m_title"], 24, weight=650)
    s.text(480, 70, L["m_sub"], 16, SOFT)
    for x, col, a, b, c, d in ((60, GOLD, "p = 1", L["m_1a"], L["m_1b"], L["m_1c"]), (350, SOFT, "p = 2", L["m_2a"], L["m_2b"], L["m_2c"]),
                               (640, BLUE, "p ≥ 3", L["m_3a"], L["m_3b"], L["m_3c"])):
        s.rect(x, 104, 260, 190, TINT[col], col, 12, 2)
        s.text(x + 130, 144, a, 26, col, weight=700); s.text(x + 130, 180, b, 16.5, INK, weight=600)
        s.text(x + 130, 212, c, 15.5, SOFT); s.text(x + 130, 262, d, 17, col, weight=650)
    s.path("M322 199h24", SOFT, 2.4, extra=arrow(SOFT)); s.path("M612 199h24", SOFT, 2.4, extra=arrow(SOFT))
    s.text(480, 340, L["m_foot"], 17, weight=600)
    s.text(480, 370, L["m_foot2"], 15.5, SOFT)
    s.text(480, 396, L["m_foot3"], 15.5, SOFT)
    s.save(name)


EN = dict(
    h_title="The heart and its two flanks", h_sub="A central pattern that does not depend on the flanks. Here p = 3; x is any number",
    h_knot="Knot", h_frac="Fraction", h_left="left flank", h_right="right flank", h_core="the heart",
    h_mirror="the two flanks must answer each other", h_ex="Example, x = 1: the knot 89/(−32) and the fraction 35/89",
    h_j="Jones polynomial of the knot", h_s="Quantum denominator of 35/89", h_co="coefficients 1 3 6 9 12 14 14 12 9 5 3 1 on both sides (up to a power of u)",
    s_title="A step that the group does not have", s_sub="The modular group only knows whole steps. Λ makes a fractional one",
    s_int="the matrix T: z → z + 1", s_frac="the matrix Λ, for p = 3: z → z + 1/3",
    s_foot="In general, Λ is a quantum version of z → z + (p − 2)/p.", s_foot2="For p = 1 the step is −1, a whole number: this is the golden ratio case.",
    n_title="How the good flanks are built (p = 3)", n_sub="Start from 1/0. Use only multiples of 3. Each fraction M/e gives a pair of flanks",
    n_start="start", n_num="numerator %s", n_foot="Allowed: any fraction M/e whose signed continued fraction has only multiples of p.",
    n_bad="5/3 = 2 − 1/3 is not allowed: 2 is not a multiple of 3, and the coincidence fails.", n_note="The numerator of both flanks is p × M. Only the first cases are drawn.",
    m_title="One theorem, one number p", m_sub="p measures the step (p − 2)/p of the translation",
    m_1a="whole step: −1", m_1b="remainder: the trivial knot", m_1c="the golden ratio", m_2a="no step: 0", m_2b="remainder: the Hopf link", m_2c="between the two",
    m_3a="fractional step", m_3b="remainder: torus link T(2, p)", m_3c="families F1 to F9, and more",
    m_foot="The remainder is the small knot that is left over when the two sides are compared as vectors.",
    m_foot2="p = 1: every golden case is obtained (checked by Lean).", m_foot3="p ≥ 3: every pair of flanks built from the two starting points works (checked by Lean).")
FR = dict(
    h_title="Le cœur et ses deux bords", h_sub="Un motif central qui ne dépend pas des bords. Ici p = 3 ; x est un nombre quelconque",
    h_knot="Nœud", h_frac="Fraction", h_left="bord gauche", h_right="bord droit", h_core="le cœur",
    h_mirror="les deux bords doivent se répondre", h_ex="Exemple, x = 1 : le nœud 89/(−32) et la fraction 35/89",
    h_j="Polynôme de Jones du nœud", h_s="Dénominateur quantique de 35/89", h_co="coefficients 1 3 6 9 12 14 14 12 9 5 3 1 des deux côtés (à une puissance de u près)",
    s_title="Un pas que le groupe ne possède pas", s_sub="Le groupe modulaire ne connaît que les pas entiers. Λ fait un pas fractionnaire",
    s_int="la matrice T : z → z + 1", s_frac="la matrice Λ, pour p = 3 : z → z + 1/3",
    s_foot="En général, Λ est une version quantique de z → z + (p − 2)/p.", s_foot2="Pour p = 1, le pas vaut −1, un nombre entier : c’est le cas du nombre d’or.",
    n_title="Comment se construisent les bons bords (p = 3)", n_sub="On part de 1/0. On n’utilise que des multiples de 3. Chaque fraction M/e donne une paire de bords",
    n_start="départ", n_num="numérateur %s", n_foot="Permis : toute fraction M/e dont la fraction continue signée n’a que des multiples de p.",
    n_bad="5/3 = 2 − 1/3 est interdit : 2 n’est pas un multiple de 3, et la coïncidence échoue.", n_note="Le numérateur des deux bords est p × M. Seuls les premiers cas sont dessinés.",
    m_title="Un seul théorème, un seul nombre p", m_sub="p mesure le pas (p − 2)/p de la translation",
    m_1a="pas entier : −1", m_1b="reste : le nœud trivial", m_1c="le nombre d’or", m_2a="pas nul : 0", m_2b="reste : l’entrelacs de Hopf", m_2c="entre les deux",
    m_3a="pas fractionnaire", m_3b="reste : l’entrelacs torique T(2, p)", m_3c="familles F1 à F9, et au-delà",
    m_foot="Le reste est le petit nœud qui subsiste quand on compare les deux côtés comme des vecteurs.",
    m_foot2="p = 1 : tous les cas dorés sont obtenus (vérifié par Lean).", m_foot3="p ≥ 3 : tous les bords construits depuis les deux départs marchent (vérifié par Lean).")

if __name__ == "__main__":
    for L, e in ((EN, ""), (FR, "_fr")):
        heart(L, "heart%s.svg" % e); shift(L, "shift%s.svg" % e); nest(L, "flanks%s.svg" % e); chart(L, "map%s.svg" % e)
