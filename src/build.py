"""Builds the pages of the repository from the sources of this folder, which contain LaTeX.
Large formulas become SVG pictures, small ones plain text with <i>, <sup> and <sub>: so the pages are readable everywhere,
even where LaTeX is not supported.   python3 build.py   (needs node and mathjax-full; the PDF files need pandoc and xelatex)"""
import hashlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PAGES = {"README.md": "README.md", "README.fr.md": "README.fr.md", "THEOREM.md": "THEOREM.md", "THEOREM.fr.md": "THEOREM.fr.md",
         "PRIOR-WORK.md": "PRIOR-WORK.md", "lean-README.md": "lean/README.md", "research-README.md": "research/README.md",
         "QUESTIONS.md": "QUESTIONS.md", "QUESTIONS.fr.md": "QUESTIONS.fr.md"}
NB = "\u00a0"
SYM = {"Lambda": "Λ", "Sigma": "Σ", "rho": "<i>ρ</i>", "delta": "<i>δ</i>", "gamma": "<i>γ</i>", "lambda": "<i>λ</i>", "varphi": "<i>φ</i>", "alpha": "<i>α</i>", "beta": "<i>β</i>",
       "kappa": "<i>κ</i>", "equiv": " ≡ ", "to": " → ", "mapsto": " ↦ ", "le": " ≤ ", "ge": " ≥ ", "ne": " ≠ ", "pm": "±", "infty": "∞", "ast": "∗", "cdot": "·", "ldots": "…",
       "thinspace": NB, "quad": NB * 2, "qquad": NB * 4, "sim": " ~ ", "leftrightarrow": " ↔ ", "longleftrightarrow": " ⟷ ", "lvert": "|", "rvert": "|", "bigl": "", "bigr": "", "displaystyle": ""}


def group(s, i):
    """argument that starts at i: {...}, a command, or one character"""
    while s[i] == " ": i += 1
    if s[i] == "{":
        d, j = 1, i + 1
        while d: d += {"{": 1, "}": -1}.get(s[j], 0); j += 1
        return s[i + 1:j - 1], j
    if s[i] == "\\":
        m = re.match(r"\\([a-zA-Z]+|.)", s[i:]); return m.group(0), i + m.end()
    return s[i], i + 1


def inline(s):
    o, i = "", 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([a-zA-Z]+|.)", s[i:]); k = m.group(1); i += m.end()
            if k in ("bar", "tilde"):
                a, i = group(s, i); o += "<i>%s%s</i>" % (a.strip(), {"bar": "\u0304", "tilde": "\u0303"}[k])
            elif k in ("mathrm", "text", "mathbf"):
                a, i = group(s, i); o += "<b>%s</b>" % a if k == "mathbf" else a
            elif k == "mathbb": a, i = group(s, i); o += {"Z": "ℤ", "Q": "ℚ", "F": "𝔽"}[a.strip()]
            elif k in ("frac", "dfrac"):
                a, i = group(s, i); b, i = group(s, i); f = lambda t: "(%s)" % inline(t) if re.search(r"[-+]", t) else inline(t); o += f(a) + "/" + f(b)
            elif k == "pmod": a, i = group(s, i); o = o.rstrip() + NB + "(mod" + NB + inline(a) + ")"
            elif k in SYM: o += SYM[k]
            elif k in (",", ";", " "): o += NB
            else: raise SystemExit("unknown command \\%s in %s" % (k, s))
        elif c in "^_":
            a, i = group(s, i + 1); t = "sup" if c == "^" else "sub"; o += "<%s>%s</%s>" % (t, inline(a).strip(), t)
        elif c == "'": o += "′"; i += 1
        elif c == "-": o += "−"; i += 1
        elif c == "=": o = o.rstrip(" ") + " = "; i += 1
        elif c == "+": o += " + " if o and not o.endswith(("(", " ")) else "+"; i += 1
        elif c == "{": a, i = group(s, i); o += inline(a)
        elif c == "<": o += " &lt; "; i += 1
        elif c == ">": o += " &gt; "; i += 1
        elif c.isalpha(): o += "<i>%s</i>" % c; i += 1
        elif c == " ": i += 1
        else: o += c; i += 1
    o = re.sub(r"(?<=[\w\)>′])−(?=[\w(<Λ∞])", " − ", o) if not re.search(r"[ (,]−|^−", o) or re.search(r"[\w>)]−", o) else o
    o = re.sub(r"(<su[pb]>)(.*?)(</su[pb]>)", lambda m: m.group(1) + m.group(2).replace(" ", "") + m.group(3), o)
    o = o.replace("</i><i>", "").replace("  ", " ").replace("( − ", "(−").strip()
    if len(re.sub(r"<[^>]+>", "", o)) < 30: o = o.replace(" ", NB)
    return o


def pictures(texs):
    out = json.loads(subprocess.run(["node", os.path.join(HERE, "tex2svg.js")], input=json.dumps(texs), capture_output=True, text=True, check=True).stdout)
    res = {}
    for t, s in zip(texs, out):
        w, h = [float(x) for x in re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups()]; x, y = [float(v) for v in re.search(r'viewBox="([-\d.]+) ([-\d.]+)', s).groups()]
        if "merror" in s: raise SystemExit("bad formula " + t)
        px, py = 700, 420
        body = s[s.index(">") + 1:s.rindex("</svg>")]
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.0f %.0f %.0f %.0f"><rect x="%.0f" y="%.0f" width="%.0f" height="%.0f" rx="320" fill="#ffffff"/><g color="#1f2a36">%s</g></svg>'
               % (x - px, y - py, w + 2 * px, h + 2 * py, x - px, y - py, w + 2 * px, h + 2 * py, body.replace("currentColor", "#1f2a36")))
        name = hashlib.sha1(t.encode()).hexdigest()[:10] + ".svg"
        open(os.path.join(ROOT, "figures", "formulas", name), "w", encoding="utf-8").write(svg); res[t] = (name, round((w + 2 * px) / 1000 * 18.5))
    return res


def main():
    src = {k: open(os.path.join(HERE, k), encoding="utf-8").read() for k in PAGES}
    disp = re.compile(r"(?m)^((?:> )?)```math\n(.*?)\n(?:> )?```[ ]*$", re.S)
    clean = lambda q, t: "\n".join(l[2:] if q and l.startswith("> ") else l for l in t.split("\n")).strip()
    for n in os.listdir(os.path.join(ROOT, "figures", "formulas")): os.remove(os.path.join(ROOT, "figures", "formulas", n))
    P = pictures(sorted({clean(m.group(1), m.group(2)) for s in src.values() for m in disp.finditer(s)}))
    for k, dst in PAGES.items():
        up = "../" * dst.count("/")
        def pic(m):
            q, t = m.group(1), clean(m.group(1), m.group(2)); n, w = P[t]; alt = re.sub(r'\s+', ' ', t).replace('"', "&quot;").replace("<", "&lt;").replace("&=", "=").replace("&", "&amp;")
            return "%s\n%s<p align=\"center\"><img src=\"%sfigures/formulas/%s\" width=\"%d\" alt=\"%s\"></p>\n%s" % (q, q, up, n, w, alt, q)
        s = disp.sub(pic, src[k]); out = []; code = False
        for l in s.split("\n"):
            if l.startswith("```"): code = not code
            if not code and "<img" not in l:
                parts = re.split(r"(\$`.+?`\$|(?<!\$)\$[^$\n]+?\$|`[^`]*`)", l)
                l = "".join(inline(p.strip("$").strip("`")) if p.startswith("$") else p for p in parts)
                if l.startswith("#"): l = re.sub(r"</?[a-z]+>", "", l)
                if "$" in l or re.search(r"\\[a-z]", re.sub(r"`[^`]*`", "", l)): raise SystemExit("left over in %s: %s" % (k, l))
            out.append(l)
        open(os.path.join(ROOT, dst), "w", encoding="utf-8").write(re.sub(r"\n{3,}", "\n\n", "\n".join(out)))
    if "--no-pdf" not in sys.argv:
        for k in ("THEOREM.md", "THEOREM.fr.md"):
            s = disp.sub(lambda m: m.group(1).rstrip() + "\n" + m.group(1) + "$$" + clean(m.group(1), m.group(2)).replace("\n", " ") + "$$\n" + m.group(1).rstrip(), src[k])
            s = re.sub(r"\$`(.+?)`\$", r"$\1$", s); s = re.sub(r"(?m)^(.*[^\n].*)\n(- )", lambda m: m.group(0) if m.group(1).startswith(("- ", "  ")) else m.group(1) + "\n\n" + m.group(2), s)
            s = re.sub(r"(?m)^(\*\*(?:Open|Ouvert)\.\*\*)\n1\. ", r"\1\n\n1. ", s); s = re.sub(r"\]\((?!http)([^)#]+)(#[^)]*)?\)", r"](https://github.com/cedrati/golden-heart-theorem/blob/main/\1)", s).replace("∎", r"$\square$")
            t, b = s.split("\n", 1); fr = k.endswith(".fr.md"); b = re.sub(r"(?m)^\*\[(English version|Version française)\].*$", "", b, count=1)
            y = "---\ntitle: \"%s\"\nauthor: \"Olivier Cedrati %s Claude (Anthropic)\"\ndate: \"%s\"\nlang: %s\n---\n" % (t[2:], "et" if fr else "and", "28 décembre 2026" if fr else "28 December 2026", "fr" if fr else "en")
            subprocess.run(["pandoc", "-f", "markdown-implicit_figures", "-o", os.path.join(ROOT, k[:-3] + ".pdf"), "--pdf-engine=xelatex", "-V", "geometry:margin=26mm", "-V", "fontsize=11pt", "-V", "colorlinks=true"], input=y + b, text=True, check=True)


main()
