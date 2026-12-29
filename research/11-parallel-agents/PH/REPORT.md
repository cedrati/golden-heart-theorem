# Piste PH : « intensité » contre « phase » — les ordres suivants κ₃, κ₄ en u = 1

Agent PH, 29/12/2026. Rien n'est commité. Scripts dans ce dossier, qui importent `../C`, `../P`, `../K`, `../T`.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Notation : κ_j(f) = j-ième cumulant de f(eˣ) en x = 0 (invariant par f ↦ ±u^k f pour j ≥ 2). Pour la fraction a/c, Σ = Σ(a/c) et J = J(a/c), comme chez K et P. Δ_j := κ_j(Σ_B) − κ_j(J_A), avec les matrices exactes A et B de K ; on a d₂ = (n/2)Δ₂.

## 1. Ordres 3 et 4 (tâche 1)

**Parité (calculé, `phlib.py`).**
- a ↦ −a (miroir) change le signe des κ impairs de Σ et de J.
- a ↦ a⁻¹ laisse J inchangé (même nœud) mais change le signe des κ impairs de Σ.
- Les κ impairs ne s'annulent donc **pas** en général ; ils sont nuls seulement si a ≡ ±a⁻¹ (amphichiralité).
- Les κ pairs sont invariants par a ↦ ±a^{±1}.
- Pour une paire (a, b) donnée à classes près, l'information neuve est donc : |κ₃| et la valeur de κ₄.

**Formules closes pour κ₃ (calculé).** Elles ont été ajustées sur c < 46, puis vérifiées **exactement** sur 936 fractions réservées (46 ≤ c ≤ 400, a négatifs compris), sans échec (`verify3.py`). On note S₁₃(a, c) = Σ_j B̄₁(j/c)·B̄₃(aj/c), qui est la somme s₃ d'Apostol, et S₃₁(a, c) = S₁₃(a⁻¹, c) :

  **κ₃(J(a/c)) = 240·(S₁₃ + S₃₁)(a, c)**,  **κ₃(Σ(a/c)) = 240·(S₁₃ − S₃₁)(a, c)**.

**Forme cotangente (calculé, à 10⁻¹⁴ près, `cotfit.py`).**
- On a S₁₃(a, c) = −(3/8c³)·Σ_k cot(πk/c)·csc²(πk/c)·cot(πka/c).
- Donc κ₃(J) = −(90/c³)·Σ_k cot(πk/c)·cot(πka/c)·[csc²(πk/c) + csc²(πka/c)].

**Réduction (démontré, preuve écrite ; calculé, `sym3.py`, `reduc3.py`).**
- Le développement de P se prolonge : ρ̃(T) = T + x²γ₂ + x³·diag(−7/6, 7/6) + x⁴(…), et l'on a diag(−7/6, 7/6) = (7/6)(ST − TS).
- Le terme d'ordre 3 est donc le **cobord** γ₃(g) = (7/6)(Sg − gS) : il n'apporte aucune classe nouvelle.
- κ₃ s'exprime alors par les seuls Φ₁(g), Φ₁(Sg) et Φ₁(gS) du lemme de P. C'est vérifié sur 185 matrices, sans échec.
- La formule « 240(S₁₃ ± S₃₁) » équivaut à une réciprocité mixte S₂₂/S₁₃. Celle-ci est **non démontrée** ; la méthode de Fourier de P devrait suffire.

**κ₄ (calculé).**
- κ₄(J) − κ₄(Σ) = 2880·S₂₂(a, c)/c − 80. L'ajustement est exact et a un résidu de 10⁻⁹.
- **Négatif** : κ₄ seul **n'est pas** combinaison linéaire ni quadratique de S₂₂, S₄₄, S₂₄, S₂₆, S₁₃², S₁₃S₃₁, s², avec des puissances de c (résidu de 15 sur des valeurs de l'ordre de 10²).
- Explication (démontré) : à l'ordre 4, γ₄(gh) = γ₄(g)h + gγ₄(h) + **γ₂(g)γ₂(h)**. Le terme de cup-produit fait intervenir une somme de Dedekind « double » (intégrale itérée d'Eisenstein), et pas une somme simple.

## 2. Solutions accidentelles de T (tâche 2) — résultat principal

**κ₃ seul (calculé, `accid.py`).** On teste les 423 paires de T vérifiant d₂ = 0 (n ≤ 600, et n premier ≤ 2500) :
- coïncidences polynomiales : 394 ;
- accidentelles : 29.
- **|κ₃| sépare les 29 accidentelles, sans exception.**
- κ₄ en sépare 27 ; les deux exceptions sont n = 161, symétriques l'une de l'autre.

**Recensement conjoint (calculé, `census3.py`, `joint.py`).** On cherche, pour n ≤ 2000 et toutes les paires d'unités, celles qui vérifient κ₂ **et** |κ₃| :
- 533 classes, dont 531 sont des coïncidences ;
- **2 accidentelles** : (1271, 526, 115) et (1315, 257, 511), deux n composés ;
- toutes deux sont tuées par **κ₄** (Δ₄ ≈ 1,1·10⁴ et −841).
- L'équation κ₃ seule a elle aussi beaucoup de solutions accidentelles : 9 592 paires avec κ₃ ≠ 0 pour n ≤ 2000.

**Le cas 161 = 7·23 (calculé).** C'est un exemple « même amplitude, phase différente ».
- Σ(51/161) = F·G et J(34/161) = F·Ḡ, où Ḡ est le miroir de G.
- Donc tous les κ pairs coïncident (κ₂, κ₄, κ₆), ainsi que |Σ|² = |J|² sur le cercle unité ; mais κ₃ ≠ 0.
- **La phase, c'est-à-dire la partie impaire, sépare là où l'amplitude échoue complètement.**

**Conjecture PH1.** La hiérarchie (κ₂, κ₃, κ₄) suffit : pour n ≤ 2000, aucune solution accidentelle ne survit à ces trois ordres.

## 3. Vraies coïncidences (tâche 3) (calculé)

- Les 394 paires du recensement de T ont |κ₃|, κ₄ et |κ₅| égaux.
- Avec les matrices exactes : dans (1,3,3) avec N ≤ 40 et (2,2,5,5,5) avec N ≤ 60, les 35 zéros de d₂ ont Δ₃ = Δ₄ = Δ₅ = 0.
- Aucun c ne vérifie d₂ ≠ 0 et Δ₃ = 0.

## 4. Jumelles (tâche 4) (calculé, `twins.py`, `anal*.py`)

**Données.** On prend les 2 500 c de plus petit |d₂| de `C/vals_…_1000.pkl`. Le d₂ recalculé coïncide avec le pkl dans 100 % des cas, et Δ₁ = 1 toujours.

**Formule close.** δ₃ := nΔ₃/6 = 40n[(S₁₃ − S₃₁)(b, n) − (S₁₃ + S₃₁)(a, n)]. C'est la partie de d₃ indépendante de la normalisation quand d₂ = 0 : on a d₃ = δ₃ + d₂(κ₁′ − 1), ce qui est cohérent avec Z.

**Niveau 1680.** Les 11 valeurs de δ₃ vont de ≈ ±55 à ±462, toutes non nulles. Elles se regroupent en quasi-paires (55,13 / −55,23 ; 169,6 / −170,0 ; 461,0 / 461,5 / −461,8), ce qui suggère des limites le long de familles. Sur les 2 500 c, min |δ₃| = 0,60.

**Structure du couple (L, M) = (d₂/240, n²Δ₃/1440) ∈ ℤ².**
- **Parité L ≡ M (mod 2).** Elle est **universelle** : 0 violation sur 1 329 paires aléatoires. Elle ne porte donc aucune information de classe.
- **Mod 7.** Chez les jumelles, L ∈ {0, ±1}, mais la case (0, 0) est très peuplée (187 cas).
- Mod 3, 5, 11 et 13 : aucune case vide.
- **Pas de loi de signe** : les quatre quadrants (signe d₂, signe Δ₃) sont peuplés (569 à 713 cas chacun).
- **Négatif** : aucune congruence ni loi de signe du couple n'interdit l'annulation simultanée.

## 5. Lien avec la « phase » de Chern–Simons (tâche 5)

**Interprétation (démontré).** Pour z = 1/(1 − ζ^k), on a Im z = ½cot(πk/c) et |z|² = ¼csc²(πk/c).
- κ₂ ∝ Σ_χ |τ_χ|² : c'est l'intensité (K).
- κ₃ ∝ Σ_χ Im z₁·Im z₂·(|z₁|² + |z₂|²) : ce sont les **arguments** des facteurs de la torsion de Reidemeister complexe.
- C'est l'analogue de poids 4 de la somme de Dedekind s(a, c) = (1/4c)Σ cot·cot, c'est-à-dire du terme de « framing » ou invariant η.

**Physique (source).** Jeffrey, *Commun. Math. Phys.* 147 (1992), lu sur https://webhomes.maths.ed.ac.uk/~v1ranick/papers/jeffrey.pdf : Z(L(p, q)) contient une phase en s(q, p). L'asymptotique est Σ_n e^{2πi r q* n²/p}·sin(2πn/p)·sin(2πq*n/p), avec CS(θ_n) = q*n²/p. Les préfacteurs étaient illisibles dans l'extraction ; je ne les ai pas utilisés.

**Négatif (calculé, `csphase.py`).** κ₃ n'est **pas** une combinaison des sommes de phase quadratique Σ_k |τ_k|² e^{2πi r k² a^{±1}/c} (r = 1, 2, 4), même en ajoutant s(a, c) : le résidu relatif vaut 3 à 97 %. La « phase » utile est l'argument de la torsion, de type Dedekind/η, et non la phase quadratique de Chern–Simons.

## Résumé (10 lignes)

1. (Calculé, exact sur 936 fractions réservées) κ₃(J) = 240(S₁₃ + S₃₁) et κ₃(Σ) = 240(S₁₃ − S₃₁), avec S₁₃ = s₃ d'Apostol. Ce sont les sommes impaires absentes de κ₂.
2. (Démontré) L'ordre 3 de la déformation est un cobord ; κ₃ se réduit au lemme de P. La réciprocité S₂₂/S₁₃ qui en résulte reste à démontrer.
3. (Calculé) κ₄(J) − κ₄(Σ) = 2880S₂₂/c − 80. κ₄ seul n'est pas une fonction des sommes simples : le cup-produit γ₂·γ₂ crée une somme double.
4. (Calculé) Les κ impairs sont la « phase » : ils changent de signe sous le miroir et sous a ↦ a⁻¹ (pour Σ), et valent Σ cot·cot·csc², c'est-à-dire les arguments de la torsion.
5. (Calculé) |κ₃| sépare les 29 solutions accidentelles de T ; κ₄ en sépare 27.
6. (Calculé) Pour n ≤ 2000, κ₂ et |κ₃| laissent 2 accidentelles (1271 et 1315), toutes deux tuées par κ₄. Conjecture : (κ₂, κ₃, κ₄) suffit.
7. (Calculé) n = 161 : Σ = F·G et J = F·Ḡ. L'amplitude est identique à tous les ordres pairs, et seule la phase diffère.
8. (Calculé) Les vraies coïncidences ont tous les Δ_j nuls.
9. (Calculé, négatif) Jumelles : δ₃ ≠ 0 au niveau 1680 (valeurs 55 à 462, en quasi-paires). Le couple (d₂/240, n²Δ₃/1440) n'obéit qu'à une parité universelle : ni loi de signe, ni congruence interdisant (0, 0).
10. (Calculé, négatif) Aucune relation exacte entre κ₃ et la phase quadratique de Chern–Simons (Jeffrey 1992) ; la bonne « phase » est de type Dedekind/η.
