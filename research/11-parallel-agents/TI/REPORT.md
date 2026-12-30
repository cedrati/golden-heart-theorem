# Piste TI : un « indice de torsion » de type signature / Rademacher / η

Agent TI, 30/12/2026. Rien n'est commité ; seuls des fichiers neufs dans ce dossier.
Étiquettes : **preuve écrite**, **calculé**, **conjecture**, **interprétation**.

*(Rapport écrit progressivement ; complet.)*

## 1. Rademacher, Meyer, Ghys pour E² (`ti1_rademacher.py`, `.txt`, `ti1_values.tsv`)

- **Vérifications (calculé).** Φ(A) = (a+d)/c − 12 sign(c) s(d,|c|) (Rademacher), Ψ = Φ − 3 sign(c(a+d)) (symbole de Rademacher). Sommes de Dedekind par réciprocité = somme naïve (k < 60) ; Φ(T) = 1, Φ(S) = 0 ; Ψ(RᵃLᵇ) = a − b ; sur 300 mots RL aléatoires : Ψ = somme alternée des exposants, invariant par conjugaison, Ψ(A⁻¹) = Ψ(JAJ) = −Ψ(A), Ψ(A²) = 2Ψ(A). 0 échec.
- **Calculé.** Ψ(E²) = 0 (et Ψ(−E²) = 0) pour **les 1 309 classes** ; tr E = −m², tr E² = m⁴ + 2.
- **Preuve écrite (lemme d'annulation « amphichiral »).** Soit I une fonction de classe sur les éléments hyperboliques d'un sous-groupe Γ de SL₂(ℤ), **impaire sous le renversement d'orientation** : I(gAg⁻¹) = −I(A) pour g ∈ Γ^± de déterminant −1. Si E ∈ Γ^±, det E = −1, alors I(E²) = I(E·E²·E⁻¹) = −I(E²), donc **I(E²) = 0**. Ψ est de ce type (Ψ(JAJ) = −Ψ(A), vérifié ci-dessus ; c'est classique : sur les hyperboliques, Ψ vaut la somme alternée Σaᵢ − Σbᵢ du mot RL réduit, et la conjugaison par W = (0,1;1,0) échange R et L, donc renverse le signe ; Barge–Ghys relient Ψ à la classe d'Euler bornée, qui change de signe avec l'orientation). Donc Ψ(E²) = 0 pour toute classe, sans calcul. Le calcul ne fait que le confirmer.
- **Conséquences (preuve écrite, en citant des théorèmes classiques).** Pour A hyperbolique, la fonction de Meyer φ(A), l'invariant η d'Atiyah du fibré en tores de monodromie A, le défaut de signature de Hirzebruch et la valeur ζ(B, 0) de Meyer–Zagier sont tous des multiples rationnels de Ψ(A) (Atiyah, *The logarithm of the Dedekind η-function*, 1987 ; Kirby–Melvin, *Dedekind sums, μ-invariants and the signature cocycle*, 1994 ; Zagier pour ζ(B,0) = (1/12)Σ(bᵢ − 3) et sa relation avec Ψ). Par le théorème de Ghys (ICM 2006, *Knots and dynamics*), Ψ(A) est l'enlacement du nœud modulaire de A avec le trèfle. **Tous ces invariants sont donc nuls pour E², pour les 1 309 classes.** Je n'ai pas revérifié chaque normalisation dans les sources ; seule la nullité est utilisée, et elle ne dépend pas des constantes.
- **Négatif.** La famille Rademacher / Meyer / Atiyah / Ghys **ne peut pas** séparer les jumelles : elle est identiquement nulle, par amphichiralité. Un indice de torsion non trivial doit être un invariant de E lui-même (qui renverse l'orientation), ou un invariant « pair ».

## 2. Signatures de l'entrelacs de classe

- **Preuve écrite.** La clôture de β_w est isotope, **comme entrelacs orienté**, à son miroir (B3 : μ_Δ(β_w) ~ β_w, et μ_Δ = miroir ∘ conjugaison par Δ, qui garde l'orientation de tresse). Or σ_ω(miroir L) = −σ_ω(L) pour la signature de Levine–Tristram. Donc **σ_ω(β̂_w) = 0 pour tout ω du cercle, pour toutes les classes.** Les « sauts » de la fonction de signature sont tous nuls. (Le passage par la formule de Gambaudo–Ghys, signature = Meyer + correction, donne la même chose puisque e(β_w) = 0 et Ψ(E²) = 0 ; je n'ai pas revérifié leur constante.)
- **Preuve écrite (pourquoi l'Alexander est un carré, et la nullité).** Posons Ê = ρ(h)K₀/√N₆ : det Ê = −1 (det ρ(h) = 1, det K₀ = −N₆) et tr Ê = −√N₆·Θ. Pour une matrice 2×2 de déterminant −1, tr(Ê²) = (tr Ê)² + 2. Comme (ρ(h)K₀)² = ρ(h)ρ(h̃)K₀² = N₆·ρ(E²) (relation tordue ρ(g̃)K₀ = K₀ρ(g)), on a ρ(E²) = Ê², donc 2 − tr ρ(E²) = −N₆Θ², et avec B3 (2 − tr = (1+t+t²)Δ, N₆ = Φ₃(t)/(−t)) : **Δ = Θ²/t pour toutes les classes**, ce que B3 avait calculé sur 10 classes. De plus, en toute racine u₀ de Θ, Ê a trace nulle et déterminant −1, donc Ê² = I : la Burau de β_w y vaut l'identité, et la **nullité** de Levine–Tristram y est maximale (2 = nombre de brins − 1) en toute racine de Θ sur le cercle. La nullité ne voit donc que l'ensemble des racines de Θ sur le cercle, rien de plus.
- **Vérifié (calculé).** Θ par une arithmétique de Laurent rapide (`tilib.py`) coïncide avec B3 (sympy) sur 9 classes ; pour les 1 309 classes, Θ est symétrique en u ↔ 1/u et Θ(1) = m² (`ti2_theta.py`, `.txt`).

## 3. Les seuls invariants « de signature » non triviaux : le cercle unité de Θ et de F

Après le §1–2, ce qui reste de la famille signature, c'est la fonction réelle Θ̂(θ) = Θ(e^{iθ}) (moitié « racine carrée » de l'Alexander, invariant de E et non de E²) et F = N₆Θ − δ² = x x̄ (la première condition des graines). **Remarque (preuve écrite)** : le critère « negative t » de `10-first-seeds` (1 063 des 1 141 stériles) est déjà un critère de signature : sur |u| = 1, F = |x|² doit être ≥ 0 ; une racine de F d'ordre impair sur le cercle l'interdit (Fejér–Riesz dit que F ≥ 0 suffit sur ℂ ; l'intégralité est la partie arithmétique, traitée par « ideal »). Les jumelles passent ce test.

**Critères écrits avant de regarder les valeurs des jumelles** (pré-enregistrement) :
- τ₁ = nombre de racines distinctes **non cyclotomiques** de Θ sur |u| = 1 (racines « de Salem ») ;
- τ₂ = nombre de changements de signe de Θ̂ sur ]0, π[ (racines d'ordre impair sur le cercle, cyclotomiques comprises) ;
- τ₃ = nombre de racines distinctes de F sur |u| = 1, et τ₃′ = nombre de racines non cyclotomiques ;
- τ₄ = Θ(e^{iπ/3}), entier algébrique réel. *Correction après coup* : j'avais écrit « le point N₆ = 0 » ; c'est faux, N₆ = 2cos 2θ − 1 s'annule en u = e^{iπ/6}. Le point calculé est q = u² = e^{2iπ/3}, soit t = −q racine primitive 6ᵉ de l'unité (Δ(t) = Θ²/t). Le critère reste celui qui a été écrit avant de voir les jumelles ; seule son étiquette change.
Test : un critère « τ = 0 » (ou « τ dans l'ensemble des valeurs fertiles ») sépare si les 166 fertiles sont d'un côté et les deux jumelles de l'autre. Le contrôle : où tombent les 1 141 stériles. Les distributions fertiles/stériles sont calculées et lues **avant** les valeurs des jumelles (`ti3_circle.py` les écrit dans des fichiers séparés).

### Résultats (`ti3_circle.py` → `ti3_circle.tsv`, `ti4_test.py` → `ti4_test.txt`, puis `ti4_test_twins.txt`)

Couverture (**calculé**, factorisation exacte sur ℤ, racines sur le cercle par Sturm en x = u + 1/u) : les 1 230 classes de somme Σc ≤ 125, dont les 166 fertiles (Σc ≤ 67) et les jumelles ; les 79 classes omises sont toutes stériles (« negative t »).

| invariant | 166 fertiles | 1 016 stériles « negative t » | 46 autres stériles | jumelles (lues en dernier) | sépare ? |
| --- | --- | --- | --- | --- | --- |
| τ₁ (racines de Salem de Θ) | 0, 4, 8, 12, 16, 20 | 0 … 228 | 0 … 24 | **12** (la cousine fertile a 12) | non |
| τ₂ (changements de signe de Θ̂) | pairs, 0 … 16 | 3 … 123 | pairs, 0 … 12 | **6** (19 fertiles ont 6) | non |
| τ₃ (racines de F sur le cercle) | 0 ou 4 | ≥ 2 | 0 ou 4 | **0** | non |
| τ₃′ (racines non cyclotomiques de F) | 0 | **> 0 pour les 1 016** | 0 | 0 | non |
| τ₄ = Θ(e^{iπ/3}) | 0 ou 1 | −1, 0, 1 | 0 ou 1 | **1** (les 6 fertiles de m = 28 ont 1) | non |

- **Négatif (calculé).** Aucun des quatre critères pré-enregistrés ne met les jumelles du côté stérile : leurs valeurs (τ₁ = 12, τ₂ = 6, τ₃ = τ₃′ = 0, τ₄ = 1) sont toutes prises par des classes fertiles. Le seul écart est « τ₂ = 6 n'existe pas chez les fertiles **de m = 28** » (qui ont 0, 8, 10, 14) : avec 6 fertiles, c'est exactement le genre de critère sur-ajusté à ne pas retenir.
- **Ce que voient ces invariants (calculé, 1 228 classes)** : ils retrouvent les critères **déjà connus**, rien de plus.
  - « negative t » ⟺ τ₃′ > 0 (F a une racine non cyclotomique sur le cercle) : 1 016/1 016 dans un sens, 212/212 dans l'autre. **Interprétation** : c'est la forme exacte du test « det M < 0 en un t rationnel » ; des racines d'ordre pair non cyclotomiques n'apparaissent jamais.
  - τ₂ impair ⟹ « negative t » (0 exception). **Preuve écrite, modulo un fait calculé** : les exposants de Θ ont tous la parité de Σc − 1 (calculé sur les 1 309 classes, `ti5_parity.txt` ; c'est une graduation ℤ/2 des entrées de ρ, non rédigée), donc Θ(−1) = (−1)^{Σc−1}m², et τ₂ est impair ⟺ Θ̂ change de signe entre 0 et π ⟺ Σc est pair : **c'est le théorème de parité (Lean, E2) en langage de signature**.
  - τ₄ = −1 n'apparaît que chez des stériles « negative t » (284), jamais chez les fertiles ni chez les 46 autres. **Conjecture faible** (trouvée après coup) ; τ₄ ∈ {−1, 0, 1} toujours (calculé). **Interprétation** : en t racine 6ᵉ de l'unité la Burau de B₃ a une image finie (classique, à vérifier dans les sources), donc tr Ê, donc Θ, prend un nombre fini de valeurs.
- **Risque de sur-ajustement.** Les critères ont été écrits avant de lire les valeurs des jumelles, et lus d'abord sur les fertiles et les stériles. Mais le choix des quatre τ suit B3 et le §1–2 ; un cinquième invariant choisi en regardant le tableau des jumelles ne vaudrait rien sans test au-delà de m = 34.

## 4. Bilan

- **Preuve écrite** : tout invariant de classe impair sous le renversement d'orientation s'annule sur E² (car E, de déterminant −1, commute avec E²). Donc Ψ(E²) = 0 (Rademacher), et avec eux Meyer, η d'Atiyah, défaut de Hirzebruch, enlacement de Ghys avec le trèfle ; et σ_ω(β̂_w) = 0 pour tout ω (amphichiralité). **Calculé** : Ψ(E²) = 0 pour les 1 309 classes.
- **Preuve écrite** : Δ(β̂_w) = Θ²/t pour toute classe (tr Ê² = (tr Ê)² + 2 avec det Ê = −1), et la Burau de β_w vaut I en toute racine de Θ (nullité maximale).
- **Négatif (calculé)** : les invariants qui restent, ceux du cercle unité de Θ et de F, retrouvent exactement « negative t » et la parité, et ne séparent pas les jumelles (τ₁ = 12, τ₂ = 6, τ₃ = 0, τ₄ = 1, toutes valeurs fertiles).
- **Interprétation.** La « torsion » cherchée n'est pas de type signature : l'amphichiralité (E renverse l'orientation) tue tout ce qui est impair, et ce qui est pair (le cercle unité de Θ et F) est déjà utilisé par le test « negative t ». Ce qui distingue les jumelles, s'il existe, est arithmétique (intégralité de x dans x x̄ = F, idéaux) ou global en c, pas une signature de la classe.
- **Non fait** : vérification de σ_ω = 0 par une matrice de Seifert (la preuve par amphichiralité suffit, mais n'est pas confirmée numériquement) ; invariants de Rademacher à caractère (Γ₀(N), N = 28 ou 196) pour E² : le lemme du §1 les annule aussi dès que E normalise le groupe et que l'invariant est impair, je ne l'ai pas vérifié cas par cas.

## 5. Fichiers

| Fichier | Rôle |
| --- | --- |
| `ti1_rademacher.py` / `.txt`, `ti1_values.tsv` | Φ, Ψ, vérifications, Ψ(E²) pour 1 309 classes |
| `tilib.py` | Θ exact rapide (Laurent en u) |
| `ti2_theta.py` / `.txt`, `ti2_theta.pkl` | Θ pour 1 309 classes, contrôle contre B3 |
| `ti3_circle.py`, `ti3_circle.tsv`, `ti3_twins.tsv`, `ti3_circle.log` | factorisation, racines sur le cercle de Θ et F (Σc ≤ 125) |
| `ti4_test.py`, `ti4_test.txt`, `ti4_test_twins.txt` | distributions fertiles / stériles, puis valeurs des jumelles |
| `ti5_parity.txt` | parité des exposants de Θ (= Σc − 1) |
