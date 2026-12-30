"""Figures of the open classes (the twins), in English and in French. Python 3, no library.   python3 make_twins_figures.py
twins_farey: the Farey tessellation coloured by parity, with the axis of E of the twins (exact).
twins_surface: the modular curve X0(28), genus 2 with 6 cusps, on which the axis closes into a loop (schematic).
twins_status: what is proved, computed and open for the twins."""
from math import gcd
from make_figures import Svg, INK, SOFT, LINE, BLUE, ORANGE, GREEN, RED, TINT, GOLD

PURPLE, TEAL, CORAL = "#6a5fc8", "#1a8f6c", "#c9542a"

def farey(L, name):
    W, H = 860, 560
    s = Svg(W, H, L["f_title"])
    s.text(W / 2, 40, L["f_title"], 22, INK, weight=600)
    s.text(W / 2, 64, L["f_sub"], 14, SOFT)
    s.text(W / 2, 84, L["f_sub2"], 14, SOFT)
    X0, X1, LFT, RGT, Y = -0.7, 1.4, 40, 820, 450
    sx = lambda x: LFT + (x - X0) / (X1 - X0) * (RGT - LFT)
    sc = (RGT - LFT) / (X1 - X0)
    fr = [(p, q) for q in range(1, 9) for p in range(int(X0 * q) - 2, int(X1 * q) + 3) if gcd(abs(p), q) == 1]
    for a, b in fr:
        for c, d in fr:
            if a * d - b * c != -1: continue
            x1, x2 = a / b, c / d
            if x2 < X0 - 0.3 or x1 > X1 + 0.3: continue
            r = (x2 - x1) / 2 * sc
            s.path("M%.1f %d A%.1f %.1f 0 0 1 %.1f %d" % (sx(x1), Y, r, r, sx(x2), Y), LINE, 1)
    xm, xp = -0.403477, 1.110041
    r = (xp - xm) / 2 * sc
    s.path("M%.1f %d A%.1f %.1f 0 0 1 %.1f %d" % (sx(xm), Y, r, r, sx(xp), Y), GOLD, 4)
    s.line(LFT, Y, RGT, Y, SOFT, 1.2)
    for p, q in fr:
        x = p / q
        if not (X0 <= x <= X1): continue
        col = PURPLE if (p % 2 and q % 2) else (TEAL if p % 2 else CORAL)
        rad = 6 if q <= 2 else 4.5 if q <= 4 else 3
        s.add('<circle cx="%.1f" cy="%d" r="%s" fill="%s"/>' % (sx(x), Y, rad, col))
    for x, t in ((-0.5, "−1/2"), (0, "0"), (0.5, "1/2"), (1, "1")):
        s.text(sx(x), Y + 26, t, 14, SOFT)
    s.text(sx(xm), Y + 48, "ξ− ≈ −0.403", 14, GOLD) if L is EN else s.text(sx(xm), Y + 48, "ξ− ≈ −0,403", 14, GOLD)
    s.text(sx(xp), Y + 48, "ξ+ ≈ 1.110" if L is EN else "ξ+ ≈ 1,110", 14, GOLD)
    lx = 70
    for col, t in ((PURPLE, L["odd_odd"]), (TEAL, L["odd_even"]), (CORAL, L["even_odd"])):
        s.add('<circle cx="%d" cy="116" r="7" fill="%s"/>' % (lx, col)); s.text(lx + 14, 121, t, 14, INK, "start"); lx += 165
    s.line(lx, 116, lx + 30, 116, GOLD, 4); s.text(lx + 38, 121, L["axis"], 14, INK, "start")
    s.text(W / 2, H - 22, L["f_foot"], 14, SOFT)
    s.save(name)

def surface(L, name):
    W, H = 860, 470
    s = Svg(W, H, L["s_title"])
    s.text(W / 2, 40, L["s_title"], 22, INK, weight=600)
    s.text(W / 2, 66, L["s_sub"], 15, SOFT)
    s.path("M170 250 C170 130 330 110 430 190 C530 110 690 130 690 250 C690 370 530 390 430 310 C330 390 170 370 170 250 Z", SOFT, 2, TINT[SOFT])
    for cx in (290, 570):
        s.add('<ellipse cx="%d" cy="250" rx="52" ry="26" fill="#ffffff" stroke="%s" stroke-width="2"/>' % (cx, SOFT))
    for x, y, up in ((235, 152, 1), (360, 132, 1), (500, 132, 1), (625, 152, 1), (300, 352, 0), (560, 352, 0)):
        d = -1 if up else 1
        s.path("M%d %d L%d %d L%d %d Z" % (x - 9, y, x, y + d * 38, x + 9, y), INK, 1.5, INK)
    s.path("M205 250 C205 175 335 175 390 225 C415 250 445 250 470 225 C525 175 655 175 655 250 C655 325 525 325 470 275 "
           "C445 250 415 250 390 275 C335 325 205 325 205 250 Z", GOLD, 4, "none", 'stroke-dasharray="14 7"')
    s.text(W / 2, 410, L["s_l1"], 15, INK)
    s.text(W / 2, 436, L["s_l2"], 14, SOFT)
    s.save(name)

def status(L, name):
    W, H = 860, 500
    s = Svg(W, H, L["t_title"])
    s.text(W / 2, 40, L["t_title"], 22, INK, weight=600)
    rows = L["t_rows"]
    y = 80
    for col, tag, text in rows:
        s.rect(40, y, 780, 52, TINT[col], col, 10, 1.5)
        s.text(60, y + 32, tag, 15, col, "start", 600)
        s.text(250, y + 32, text, 15, INK, "start")
        y += 64
    s.text(W / 2, H - 22, L["t_foot"], 14, SOFT)
    s.save(name)

EN = dict(
    f_title="The axis of the twins on the Farey tessellation",
    f_sub="Each fraction is coloured by the parity of its numerator and denominator;", f_sub2="each Farey triangle has one vertex of each colour",
    odd_odd="odd / odd", odd_even="odd / even", even_odd="even / odd", axis="axis of E of the twins",
    f_foot="E mod 2 permutes the three colours: swapping two means sterile (Lean); the twins keep all three colours.",
    s_title="The surface where the question lives: X₀(28)",
    s_sub="The admissible points of a class form one orbit of Γ₀(28)±; the axis of E closes into a closed geodesic",
    s_l1="genus 2, 6 cusps, loop of length ≈ 13.3 (the drawing of the loop is schematic)",
    s_l2="28 = 2² × 7: the factor 2² reads the colours (parity), the factor 7 the level-7 symmetry (mod-7 law)",
    t_title="The twins (1,9,11,2,2) and (1,2,2,11,9): where things stand",
    t_rows=[(GREEN, "Lean", "if n ≢ ±2 (mod 7), no coincidence"), (GREEN, "Lean", "double zero at u = 1, and mirror: d₂(E·c) = −d₂(c)"),
            (BLUE, "Computed", "no coincidence with n ≤ 10¹¹ (completeness: written proof)"),
            (BLUE, "Computed", "|d₂| ≥ 1680 = 240 × 7 for every denominator ≤ 1000"),
            (ORANGE, "Written proof", "no other symmetry: the matrices commuting with E are ±Eᵏ"),
            (RED, "Open", "n ≡ ±2 (mod 7) and n > 10¹¹")],
    t_foot="n is the common determinant of the two knots; d₂ is the integer that a coincidence forces to vanish.")
FR = dict(
    f_title="L’axe des jumelles sur le pavage de Farey",
    f_sub="Chaque fraction est colorée selon la parité de son numérateur et de son dénominateur ;", f_sub2="chaque triangle de Farey a un sommet de chaque couleur",
    odd_odd="impair / impair", odd_even="impair / pair", even_odd="pair / impair", axis="axe de E des jumelles",
    f_foot="E modulo 2 permute les trois couleurs : en échanger deux rend stérile (Lean) ; les jumelles gardent les trois couleurs.",
    s_title="La surface où vit la question : X₀(28)",
    s_sub="Les points admissibles d’une classe forment une seule orbite de Γ₀(28)± ; l’axe de E s’y referme en géodésique fermée",
    s_l1="genre 2, 6 pointes, boucle de longueur ≈ 13,3 (le tracé de la boucle est schématique)",
    s_l2="28 = 2² × 7 : le facteur 2² lit les couleurs (parité), le facteur 7 la symétrie de niveau 7 (loi modulo 7)",
    t_title="Les jumelles (1,9,11,2,2) et (1,2,2,11,9) : où on en est",
    t_rows=[(GREEN, "Lean", "si n ≢ ±2 (mod 7), aucune coïncidence"), (GREEN, "Lean", "zéro double en u = 1, et miroir : d₂(E·c) = −d₂(c)"),
            (BLUE, "Calculé", "aucune coïncidence avec n ≤ 10¹¹ (complétude : preuve écrite)"),
            (BLUE, "Calculé", "|d₂| ≥ 1680 = 240 × 7 pour tout dénominateur ≤ 1000"),
            (ORANGE, "Preuve écrite", "pas d’autre symétrie : les matrices qui commutent avec E sont ±Eᵏ"),
            (RED, "Ouvert", "n ≡ ±2 (mod 7) et n > 10¹¹")],
    t_foot="n est le déterminant commun des deux nœuds ; d₂ est l’entier qu’une coïncidence force à s’annuler.")

if __name__ == "__main__":
    for L, e in ((EN, ""), (FR, "_fr")):
        farey(L, "twins_farey%s.svg" % e); surface(L, "twins_surface%s.svg" % e); status(L, "twins_status%s.svg" % e)
