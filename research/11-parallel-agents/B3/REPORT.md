# Piste B3 : le groupe de tresses à trois brins

Agent B3, 30/12/2026. Rien n'est commité ; seuls des fichiers neufs dans ce dossier. Calculs petits et exacts (sympy ; SnapPy pour les volumes, dans un venv à part).
Étiquettes : **preuve écrite**, **calculé (exact)**, **calculé (numérique)**, **conjecture**, **interprétation**.

*(Rapport écrit progressivement ; complet.)*

## 1. ρ est la représentation de Burau réduite, mais avec t = −q (`s1_burau.py`, `s1_burau.txt`)

Conventions : π : B₃ → SL₂(ℤ), σ₁ ↦ T, σ₂ ↦ STS⁻¹ = L⁻¹ ; Burau réduite ψ(σ₁) = (−t, 1; 0, 1), ψ(σ₂) = (1, 0; t, −t).

- **Calculé (exact) et preuve écrite.** Avec D = diag(1, u⁻¹) :
  ρ(π(β)) = u^{−e(β)} · D ψ(β)|_{t=−u²} D⁻¹ pour toute tresse β (e = somme des exposants).
  Il suffit de le vérifier sur σ₁, σ₂ (fait exactement). Donc ρ∘π est la Burau réduite **tordue par le caractère** σᵢ ↦ u⁻¹, au point **t = −q = −u²**, et non t = q.
- **Preuve écrite (non).** t = +q est impossible, même à scalaire et conjugaison près : le rapport des valeurs propres de ψ(σ₁) est −t, celui de ρ(T) est u^{±2} = q^{±1}. Donc t = −q^{±1} seulement. Le point u = 1 est t = −1 : c'est la spécialisation classique de Burau en la représentation symplectique entière (B₃ → SL₂(ℤ)), et le point « déterminant » du polynôme de Jones.
- **Calculé (exact).** ψ(Δ²) = t³I (centre), ρ(Δ²) = −I = ρ(S²), ρ(Δ) = ρ(S)⁻¹ (Δ = σ₁σ₂σ₁ le Garside, π(Δ) = S⁻¹). La torsion u^{−e} est exactement ce qui tue Δ⁴, d'où la factorisation par SL₂(ℤ) = B₃/⟨Δ⁴⟩.
- **Preuve écrite (avec un théorème classique).** Burau de B₃ est fidèle (Magnus–Peluso). Si ρπ(β) = I, alors ψ(β) = u^{e}·I est scalaire. Comme ψ est fidèle, β est central, donc β = Δ^{2k}. Comme ρ(Δ²) = −I, k est pair, et β ∈ ⟨Δ⁴⟩ = ker π. Donc ρ est **fidèle sur SL₂(ℤ)** pour u transcendant.
- **K₀ n'est pas une tresse ; c'est le miroir.** **Calculé (exact) + preuve écrite.** W = −J·S avec J = diag(1, −1), donc g̃ = WgW = J(SgS⁻¹)J. Sur B₃ : conjuguer par J envoie σᵢ ↦ σᵢ⁻¹ (l'automorphisme **miroir**, qui engendre Out(B₃) ≅ ℤ/2, Dyer–Grossman), et conjuguer par S = π(Δ)⁻¹ échange σ₁ ↔ σ₂. Donc g ↦ g̃ est **miroir ∘ conjugaison par Δ**, soit σ₁ ↦ σ₂⁻¹, σ₂ ↦ σ₁⁻¹. La relation ρ(g̃)K₀ = K₀ρ(g) dit que K₀ réalise cet automorphisme extérieur dans ρ, **au même u**. K₀² = N₆·I et det K₀ = −N₆ : K₀/√N₆ est une involution de déterminant −1. Elle n'est pas dans u^ℤ·ρ(B₃), où tous les déterminants valent 1 : c'est l'image de W ∈ GL₂(ℤ) \ SL₂(ℤ), un renversement d'orientation du tore. L'intertwiner du miroir pur est K_J = ρ(S)⁻¹K₀ = (1, −δ; −δ, −1).
- **Interprétation.** ρ s'étend en une représentation projective de GL₂(ℤ) ≅ (B₃ ⋊ ⟨miroir⟩)/⟨Δ⁴⟩, c'est-à-dire du groupe modulaire étendu du tore, W ↦ K₀/√N₆. Le miroir d'une tresse change normalement t en t⁻¹. Ici, il est réalisé au même t, car ψ est unitaire pour la forme de Squier. **Calculé (exact)** : Ω = F⁻ᵀS⁻¹, avec F le miroir de §8 (ρ̄(g)F = Fρ(g)), vérifie ρ̄(g)ᵀΩρ(g) = Ω et Ω̄ᵀ = −Ω (forme anti-hermitienne de Squier, à normalisation près).
- **Preuve écrite (réductibilité).** N₆ = δ² + 1 = Φ₃(t)/(−t). En N₆ = 0, c'est-à-dire t racine primitive cubique de 1 (q racine primitive 6ᵉ), K₀ est de rang 1. La relation tordue montre alors que Im K₀ est une droite stable par tout ρ(g). On retrouve ainsi le fait classique que Burau réduite de B₃ est réductible exactement en 1 + t + t² = 0, et c'est aussi le point où V_K(e^{2iπ/3}) = 1 pour tout nœud : la seule valeur de t où K₀, et donc toute la construction, dégénère.

## 2. Les classes de m = 28 comme tresses (`b3lib.py`, `s2_classes.py/.txt`, `s5_snappy.py/.txt`)

**Dictionnaire (preuve écrite).** Comme (c, 1; 1, 0) = T^c W et WTW = L, un mot (c₁, …, c_k), toujours de longueur k impaire puisque det E = −1, donne
E₀ = −T^{c₁}L^{c₂}⋯T^{c_k}·W et h₀ = E₀W = −T^{c₁}L^{c₂}⋯T^{c_k}.
Avec T = π(σ₁) et L = π(σ₂⁻¹) : **h₀ = π(Δ²·σ₁^{c₁}σ₂^{−c₂}σ₁^{c₃}⋯σ₁^{c_k})**. Vérifié exactement pour les 10 classes.

- **Ce qui est invariant (preuve écrite).** Changer h dans sa classe, c'est-à-dire h ↦ g⁻¹hg̃, revient à conjuguer E. Comme e(g̃) = −e(g), l'exposant de h n'est défini que modulo 2 ; on observe e = 9 pour les jumelles et 5 pour leur miroir. La clôture de h n'est **pas** un invariant de classe. Le bon objet est E lui-même, une « tresse renversant l'orientation » (h·miroir) dans B₃ ⋊ ℤ/2, ou bien son carré E² = h·h̃, qui est une vraie tresse.
- **La tresse de classe (preuve écrite + calculé).** On relève E₀² de façon canonique, sans puissance de Δ, en
  β_w = σ₁^{c₁}σ₂^{−c₂}⋯σ₁^{c_k} · σ₂^{−c₁}σ₁^{c₂}⋯σ₂^{−c_k}.
  C'est une 3-tresse **cycliquement alternée** (forme générique pseudo-Anosov de Murasugi) ; sa clôture est donc un entrelacs alterné. On a β_w = X·μΔ(X) et μΔ(β_w) = YX ~ XY, où μΔ : σ₁ ↦ σ₂⁻¹, σ₂ ↦ σ₁⁻¹ est une involution. Donc **la clôture de β_w est amphichirale** (preuve écrite ; SnapPy le confirme pour les 10 classes, `s5`). Le mot miroir (lu à l'envers) donne la tresse renversée, c'est-à-dire le même entrelacs muni de l'orientation opposée.

**Invariants (calculé, exact sauf volumes).** Pour les 10 classes testées : jumelles, miroir, témoin et son miroir, cousine, (1,4,8,3,5), (1,5,3,8,4), (1,27,27), et les deux stériles « idéal » (2,5,3,3,6), (2,6,3,3,5).

| invariant de β_w | valeur | sépare ? |
| --- | --- | --- |
| somme des exposants | 0 (toujours, preuve écrite : e(h̃) = −e(h)) | non |
| permutation / composantes | identité / 3 composantes (E ≡ I mod 2) | non |
| enlacements deux à deux | 0, 0, 0 | non |
| Garside | inf = −Σc, sup = +Σc, longueur canonique 2Σc | non (c'est la somme du mot) |
| det ψ(β_w) | 1 | non |
| déterminant de l'entrelacs | \|Δ(−1)\| = 614 656 = **28⁴ = m⁴** | non |
| Alexander | **un carré parfait** : Δ_{β̂_w}(t) = t⁻¹·Θ(t)² | non (toujours) |
| volume hyperbolique (SnapPy) | jumelles 41,40 ; témoin 50,35 ; cousine 48,57 ; (1,4,8,3,5) 45,38 ; (1,27,27) 23,95 | non (numérique, aucun ordre) |
| groupe de symétries (SnapPy) | ℤ/2 (jumelles, témoin, 14835, stériles), (ℤ/2)² (cousine, 1-27-27) | non |

- **Le pont avec les objets du projet (preuve écrite, vérifié exactement).** Avec ψ unimodulaire sur β_w (e = 0) et 2 − tr = det(I − ψ) = (1 + t + t²)·Δ, on obtient Θ = −tr(ρ(h)K₀)/N₆, un polynôme de Laurent. Autrement dit : **la trace « tordue » tr(ρ(h)K₀), qui gouverne la condition palindrome de §9, est −N₆ fois la racine carrée de l'Alexander de l'entrelacs amphichiral β̂_w**. La première condition des graines se réécrit alors x x̄ = N₆·Θ − δ². Que l'Alexander soit un carré est cohérent avec le théorème de Hartley–Kawauchi pour les nœuds fortement amphichiraux négatifs (**interprétation** : ici ce sont des entrelacs, et je ne vérifie pas leurs hypothèses).
- **Que devient m ? (preuve écrite).** det(I − E) = 1 − tr E + det E = m² : **E est un difféomorphisme linéaire du tore, renversant l'orientation, avec exactement m² = 784 points fixes** (Lefschetz). E² en a m⁴. Par Birman–Hilden, le revêtement double ramifié de S³ le long de β̂_w est le livre ouvert de page Σ_{1,1} (tore troué) et de monodromie E² sur H₁ ; d'où |H₁| = |det(I − E²)| = m⁴, ce qui est le déterminant calculé. m est donc la « racine carrée de la torsion » de ce revêtement.
- **La parité en langage de tresses (preuve écrite).** B₃ → S₃ (permutation des brins) se factorise par SL₂(ℤ) → SL₂(𝔽₂) ≅ S₃. Comme S ≡ W (mod 2) et π(Δ) = S⁻¹, on a **E mod 2 = permutation de la tresse h·Δ**. La signature d'une permutation de tresse est (−1)^{e}. Donc : E mod 2 est une involution ⟺ hΔ est une permutation impaire, c'est-à-dire une transposition ⟺ e(h) est pair ⟺ la somme du mot est paire (e(h₀) = 6 + c₁ − c₂ + ⋯ ≡ Σc). **Le théorème de parité (Lean) dit : si la tresse « h suivi du demi-tour Δ » échange deux brins, la classe est stérile.** Les jumelles et toutes les classes fertiles de m = 28 ont hΔ pure (E ≡ I mod 2) ; la parité ne les sépare pas, ce que E2 savait déjà.

## 3. Une propriété de B₃ qui sépare les jumelles ? (`s3_cyclo.py/.txt`, `s4_spectrum.py/.tsv`, `s6_candidate.txt`)

**Tout ce qui est « classique » dans le tableau du §2 est négatif** (calculé) : composantes, enlacements, Garside, déterminant, forme carrée de l'Alexander, amphichiralité, ordre des symétries, volume. Rien ne distingue les jumelles des 5 classes fertiles de m = 28.

**Le spectre cyclotomique de Θ** (calculé, exact, sur les 1 175 classes de somme ≤ 80, dont les 166 fertiles). On note, en q = u², les multiplicités des Φ_n(q) qui divisent Θ. Par Cayley–Hamilton, Φ_n(q) | Θ signifie que ρ̂(E) est de trace nulle en q = ζ_n, donc **ρ_{ζ_n}(E²) est scalaire** : E² meurt projectivement dans la spécialisation de Burau en t = −ζ_n (preuve écrite). En q = i, c'est le quotient octaédral S₄ = PSL₂(ℤ/4) ; en q = ζ₇, c'est le groupe triangulaire (2,3,7), où ρ(T)⁷ est scalaire. Lire ρ_{ζ₇} comme la représentation fuchsienne de (2,3,7), à conjugaison galoisienne près, est une **interprétation non vérifiée**.

| m = 28 | Φ_n(q) dans Θ | reste non cyclotomique (degré en u) |
| --- | --- | --- |
| jumelles, miroir | Φ₂² Φ₄² | 36, irréductible |
| témoin, témoin* | Φ₂² Φ₄ Φ₇ | 12 |
| (1,4,8,3,5), (1,5,3,8,4) | Φ₂² Φ₄ Φ₇ Φ₈ | 12 |
| cousine (2,2,5,5,5) | Φ₂² Φ₄ | 28 |
| (1,27,27) | Φ₂² Φ₄² Φ₇² Φ₁₄² Φ₂₈² | 0 (Θ entièrement cyclotomique) |
| stériles (2,5,3,3,6), (2,6,3,3,5) | Φ₂² Φ₄² Φ₇ | 12 |

- **Négatif (calculé).** Pris un par un, aucun critère naturel ne sépare : « pas de Φ₇ » (68 fertiles l'ont aussi, dont la cousine), « reste de grand degré » (85 fertiles), « Φ₄² » ((1,27,27) l'a aussi).
- **Un candidat survit, mais il est sur-ajusté (calculé, conjecture de travail faible).** « Spectre exactement {Φ₂², Φ₄²}, avec un reste non cyclotomique » : vrai pour les deux jumelles, **faux pour les 166 classes fertiles**, vrai pour 10 classes stériles (6 de m = 28, 4 de m = 32, déjà exclues par d'autres raisons). Il a été trouvé après coup, en combinant deux conditions. Il ne dit rien de pourquoi une coïncidence serait impossible, et le second ordre en q = i (Φ₄ simple ou double) est justement un « jet » quantique que les invariants 2-adiques de E, tous égaux selon E2, ne voient pas. À tester sur m > 34 avant d'y croire.
- **Remarque (preuve écrite).** Φ_{p^k}(q) | Θ force p | m, car Θ(ζ_{p^k}) ≡ Θ(1) = m² modulo (1 − ζ). Pour m = 28, seuls 2 et 7 peuvent donc apparaître parmi les puissances de premiers. Le point Φ₇ est le pendant « quantique » de la loi mod 7 : pour toutes les classes de m = 28, Θ(ζ₇) ≡ 0 mod (1 − ζ₇). Les classes fertiles « proches » ont Θ(ζ₇) = 0 exactement, les jumelles non, mais la cousine fertile non plus.

## 4. Une coïncidence comme égalité de chemins (interprétation)

- **Deux chemins, deux bouchons.** e₁ et w sont les deux droites propres de ρ(σ₁) (valeurs propres u, u⁻¹), et J(A), Σ(B) sont les coefficients ⟨e₂*, ρ(A)w⟩ et ⟨e₂*, ρ(B)e₁⟩. Une coïncidence égale deux coefficients matriciels de la même représentation de Burau tordue : deux chemins A, B de B₃/⟨Δ⁴⟩, fermés aux deux bouts propres opposés de σ₁ (clôture « plat » d'une tangle rationnelle, Lawrence–Rosenstein). Par Converse.lean, c'est exactement : **la transformation de Möbius M(u) = ρ̂(E) − I envoie un q-rationnel [c]_q (Morier-Genoud–Ovsienko) sur un q-rationnel [c′]_q**.
- **Une équivariance de Hecke accidentelle.** En u = 1, M = E − I est une matrice entière de déterminant −m², et c′ = (E − I)·c : M est donc un opérateur de Hecke de degré m². Or la q-déformation n'est équivariante que pour SL₂(ℤ) (ρ), pas pour GL₂(ℚ). Une coïncidence est un point c où la q-déformation commute « par accident » avec la correspondance de degré 784 définie par E − I. Dans la variété des représentations, c'est l'intersection de la courbe u ↦ M(u)·[c]_q avec l'ensemble discret des cusps quantiques, **identiquement en u** : une intersection improbable (« unlikely intersection »).
- **Quel invariant pourrait l'obstruer ?** Il faudrait (a) une fonction des polynômes de Jones seuls, donc égale des deux côtés à la coïncidence ; (b) SL₂(ℤ)-équivariante, ou cocyclique, le long des chemins ; (c) qui change de façon contrôlée sous la correspondance de Hecke E − I. d₂ remplit (a) et (b), c'est un cocycle de poids 4 (MF), mais sa classe est la même pour les jumelles et pour les classes fertiles. Le §3 suggère une autre famille : les valeurs de ρ aux racines de l'unité, où l'image devient un groupe triangulaire (2,3,n) et où E² peut, ou non, devenir trivial. Mais ces valeurs sont des invariants de la **classe**, pas des points c. Or MK3 montre qu'aucun invariant de classe ne trie les points c. Il faudrait donc un invariant de la classe qui contrôle **l'existence** d'un point, par exemple un nombre d'intersection, ou une hauteur sur la courbe du revêtement de degré m² (**interprétation, pas un programme vérifié**).
- **Le pont « méta » (interprétation, classique).** Les sommes de Dedekind–Rademacher qui donnent d₂ sont aussi, dans la littérature classique (Atiyah, *The logarithm of the Dedekind η-function* ; Meyer ; Kirby–Melvin ; Gambaudo–Ghys pour les signatures des 3-tresses), des défauts de signature, des invariants η et des signatures de Levine–Tristram de clôtures de 3-tresses. L'exclusion « t négatif » de §9 (det M < 0 sur le cercle unité) est de cette nature hermitienne : c'est la forme de Squier en |u| = 1. C'est le même objet (le cocycle de Rademacher sur SL₂(ℤ) = B₃/⟨Δ⁴⟩) vu en théorie des nombres, en topologie des tresses et en géométrie des 3-variétés. À vérifier dans les sources avant de l'écrire ailleurs.

## 5. Bilan

- **Preuves écrites** : ρ∘π = u^{−e}·D ψ|_{t=−u²} D⁻¹ (t = −q, et non +q) ; ρ est fidèle sur SL₂(ℤ) (via Magnus–Peluso) ; g ↦ g̃ est miroir ∘ Δ, et K₀ réalise ce renversement d'orientation (image de W ∈ GL₂(ℤ)) ; réductibilité en Φ₃(t) = 0 ; la tresse de classe β_w = relevé de E² est cycliquement alternée, d'exposant 0, et sa clôture est amphichirale ; m² = nombre de points fixes de E sur le tore, m⁴ = |H₁| du revêtement double ; parité ⟺ « hΔ est une transposition ».
- **Calculé (exact)** : Alexander(β̂_w) = Θ²/t avec Θ = −tr(ρ(h)K₀)/N₆, pour 10 classes ; déterminant m⁴ ; spectre cyclotomique de 1 175 classes.
- **Négatif** : aucun invariant classique de tresse (composantes, enlacements, Garside, déterminant, volume, symétries) ne sépare les jumelles des fertiles de m = 28.
- **Candidat, faible** : spectre {Φ₂², Φ₄²} avec un reste non cyclotomique (jumelles oui, 0 fertile sur 166, 10 stériles), trouvé après coup.

## 6. Fichiers

| Fichier | Rôle |
| --- | --- |
| `b3lib.py` | ρ, ψ, π, mots, tresse de classe, Garside (B₃), enlacements |
| `s1_burau.py` / `.txt` | §1 : identification à Burau, Δ, K₀, miroir, Squier, réductibilité |
| `s2_classes.py` / `.txt` | §2 : 10 classes, invariants exacts, Alexander = Θ²/t |
| `s3_cyclo.py` / `.txt` | §3 : facteurs cyclotomiques de Θ (10 classes, factorisation complète) |
| `s4_spectrum.py` / `.tsv` | §3 : spectre cyclotomique de 1 175 classes (somme ≤ 80 ; n testés ≤ 2·deg + 1, un Φ_n de très grand n/φ(n) pourrait manquer ; vérifié contre la factorisation complète de `s3` sur m = 28) |
| `s5_snappy.py` / `.txt` | SnapPy (venv /tmp/venv, non fourni) : volumes, symétries, amphichiralité |
| `s6_candidate.txt` | le candidat sur-ajusté et ses porteurs |
