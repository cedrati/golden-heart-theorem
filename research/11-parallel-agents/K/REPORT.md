# Piste K : d₂ comme différence d'invariants de deux nœuds rationnels

Agent K, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils importent `../C/lib.py` et `../O/fastd2.py`.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. En bref

La réponse est oui, sous une forme précise. Le point de développement u = 1 correspond à **t = −1** (le point du déterminant), et non à t = 1. Ce qui compte n'est donc pas a₂ ni V⁽ᵏ⁾(1). C'est la **dérivée seconde logarithmique de Jones en t = −1**, qui s'exprime par une somme paire de poids 4 : la norme L² de la torsion de Reidemeister du revêtement double ramifié L(n, a).

Formule finale (démontré + calculé) :

  **d₂(c) = ε·[ (15/(2n))·(C(n, b) − C(n, a)) − 2(n² − 1)/n ]**

où C(n, x) = Σ_{k=1}^{n−1} csc²(πk/n)·csc²(πkx/n).

## 1. Les deux objets attachés à c (démontré, preuve écrite ; calculé)

**Données.** On prend g_c = gmat(c), g_{c′} = gmat(c′), h = E·W, et on pose

  B = g_{c′}⁻¹ g_c,  A = g_{c′}⁻¹ h g̃_c S T.

**Identité.** On a, **sans aucune unité** :

  D_c(u) = Σ(B) − u·J(A).

*Preuve.*
- Par `ML_conj`, l'ADN h′ = g_c⁻¹ h g̃_c donne M′ = ρ(g_c)⁻¹ M ρ(g_c).
- On prend g₂ = g_{c′}⁻¹ g_c et g₁ = g₂h′. Alors X = ρ(g₂)M′ = ρ(g_{c′})⁻¹ M ρ(g_c).
- Donc X₁₀ = (ρ(g_{c′})⁻¹ M v_c)₂ = det(v_{c′}, M v_c) = −D_c.
- On conclut par `corner_formula` : J(g₁ST) − u⁻¹Σ(g₂) = u⁻¹X₁₀. ∎

**Contrôle (calculé, `step1_identity.py`).** Égalité exacte de polynômes de Laurent :
- 123 c des jumelles : 0 désaccord ;
- 4 × 200 c de 4 classes fertiles : 0 désaccord.

**Lecture.**
- J(A) est le Jones du nœud ou entrelacs rationnel K_A = n/(−a), où (a, n) est la première colonne de A.
- Σ(B) est le q-dénominateur (au sens de MGO) de b/n, où (b, n) est la première colonne de B. Ce n'est **pas**, en général, un polynôme de Jones : il ne coïncide avec le Jones d'un entrelacs à 2 ponts que pour 26 fractions sur 472 (s < 40 ; calculé, `step3b_sigma_jones.py`).

## 2. Variable de Jones (calculé)

**J(γ) = ±u^k·V_K(t = −u^{∓2})**, avec K = s/(−a). C'est vérifié sur les 473 fractions s < 40, nœuds et entrelacs, contre un crochet de Kauffman calculé indépendamment (`jones.py`, `step2*.py`), à miroir près.

Donc **u = 1 ⇔ t = −1** (J(1) = s = det K). La piste (i), qui portait sur a₂ et V⁽ᵏ⁾(1), vit en u = ±i ; elle est **sans objet** pour d₂ et n'a pas été testée plus avant.

## 3. d₂ par un invariant d'unité (démontré, preuve écrite ; calculé)

**Définition.** Pour f ∈ ℤ[u^{±1}], on pose κ₂(f) = (d/dx)² log f(eˣ) en x = 0. C'est la variance des exposants pondérés par les coefficients. Elle est invariante par f ↦ ±u^k f et par miroir.

**Formule.** Comme D_c = O((u − 1)²), les deux termes ont même valeur n et même dérivée logarithmique en u = 1. On en tire :

  **d₂(c) = (n/2)·[κ₂(Σ_B) − κ₂(J_A)]**, avec n = B₂₁ signé.

Contrôle (`step3_kappa.py`) : 300 c des jumelles, 0 désaccord avec |d₂| du pkl ; 818 c fertiles, 0 désaccord avec D_c.

**Lien avec Jones.** κ₂(J_A) = 4·κ₂^V(K_A), avec

  κ₂^V(K) = −V′/V + V″/V − (V′/V)², pris en t = −1.

C'est la dérivée seconde de log V(−e^y). Le premier ordre, V′(−1)/V(−1), est celui de Mullins (Casson–Walker, voir PRIOR-WORK). Chez nous, il est dépendant de l'unité et s'annule identiquement dans D_c.

## 4. Formule close en sommes paires de poids 4 (calculé)

On pose S₂₂(a, c) = Σ_{j mod c} B̄₂(j/c)·B̄₂(aj/c).

**Formules (`step4f.py`).** Elles ont été ajustées exactement sur c < 30, puis vérifiées exactement sur 1 200 fractions avec 30 ≤ c < 80, sans échec :

  κ₂(Σ_{a/c}) = 60·c·S₂₂(a, c) − 11/3 + 2/c²
  κ₂(J_{a/c}) = 60·c·S₂₂(a, c) + 1/3 − 2/c²

Donc κ₂(J) − κ₂(Σ) = 4 − 4/c² pour une même fraction.

**Résultats négatifs, à garder.**
- Les fits avec s₃ (Apostol), s, s² et des monômes (`step4b`–`step4e`) sont **incompatibles**.
- La raison : κ₂ est pair en a et invariant par a ↦ a⁻¹ (mod c), alors que s₃ est impair.
- Le s₃ de B/W n'apparaît qu'à travers des fractions de petit dénominateur (z/14Y) après réciprocité.

**Formule finale (`step5_d2_S22.py`).**

  **d₂(c) = ε·[30n²·(S₂₂(b, n) − S₂₂(a, n)) − 2n + 2/n]**, avec ε = signe de B₂₁.

Contrôle :
- 60 c des jumelles (n jusqu'à environ 10⁴) : 0 désaccord avec D_c, 0 avec |d₂| du pkl ;
- 700 c de 4 classes fertiles : 0 désaccord, et tous les sols ont bien d₂ = 0.

**Lien avec les cosécantes (calculé en flottant, résidu < 4·10⁻⁷, c < 60 ; `step6_csc.py`).**

  Σ_{k=1}^{c−1} csc²(πk/c)·csc²(πka/c) = 4c³·S₂₂(a, c) − 1/9.

## 5. Reformulation topologique

**Torsion.** Soit τ_χ la torsion de Reidemeister de L(n, x) pour un caractère χ ≠ 1, et soit 𝒯(n, x) = Σ_{χ≠1} |τ_χ|² = C(n, x)/16. On a alors :

- κ₂^V(K(n, a)) = (15/4n²)·C(n, a) + (n² − 1)/(12n²) (calculé ; contrôle à la main sur le trèfle : 14/9) ;
- **d₂(c) = ε·[(120/n)·(𝒯(L(n, b)) − 𝒯(L(n, a))) − 2(n² − 1)/n]** (démontré à partir des formules calculées du §4).

**« d₂(c) ≠ 0 » équivaut à : 𝒯(L(n, b)) − 𝒯(L(n, a)) ≠ (n² − 1)/60.**

Autrement dit, la variance de Jones en t = −1 du nœud K_A diffère de celle du q-rationnel b/n d'exactement 4 − 4/n². Le 240 = 16·15 qui divise les d₂ des jumelles apparaît naturellement ici.

**Littérature (conjecture).** Je n'ai pas trouvé que 𝒯 ou V″(−1) soit un invariant classique nommé des espaces lenticulaires. Les sommes csc·csc et cot·cot sont étudiées en théorie des nombres (p. ex. arXiv:1811.00361, qui donne Σcsc² = (p² − 1)/3), mais sans lien topologique. Le rapprochement avec Ohtsuki/Lescop n'est pas vérifié.

## 6. Ce qui reste

1. Les formules κ₂ = 60cS₂₂ + … sont **calculées, pas démontrées**. Pistes de preuve :
   - montrer que κ₂ ne dépend que de a mod c (c'est le cas par invariance de jauge ρ(T)w = u⁻¹w) ;
   - puis vérifier l'équation fonctionnelle sous S avec la réciprocité de S₂₂ (somme de Rademacher–Hall–Wilson–Zagier).
2. La non-annulation reste une **conjecture**. Elle est désormais équivalente à une inégalité entre deux sommes de cosécantes de même module n.
