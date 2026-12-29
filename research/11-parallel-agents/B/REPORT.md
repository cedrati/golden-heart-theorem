# Piste B : réduction de type Hecke, cocycle d'Eisenstein de poids 4, loi mod 7

Agent B, 29/12/2026. Rien n'est commité. Scripts dans ce dossier (ils importent `../W/wlib.py` et `../O/fastd2.py`).
Étiquettes : **démontré (preuve écrite)**, **calculé** (vérifié par programme dans les bornes dites), **conjecture**.
Jumelles (1,9,11,2,2), E = (−575,−232;−518,−209), m = 28, A = E − I. Signe de d₂ : celui de `fastd2`/d2form.

## 0. En bref

1. **Réduction de Hecke explicite** (démontré + calculé 43 578/43 578). Avec V f = (14z, Y), on a
   **d₂ = 28·[Ψ(z, 14Y) − Ψ(14z, Y)] − 10·(30786 z² + 123355 zY + 165186 Y²)**.
   Les termes rationnels « minuscules » de W1 s'annulent **exactement**.
2. **Paramétrisation** (démontré, et calculé sans exception pour N, |e| ≤ 400) : c est admissible ⟺ z et Y sont premiers entre eux et tous deux premiers à 14.
3. **Interprétation** (démontré, modulo Eichler–Shimura, résultat classique cité) : y est un multiple non nul de la classe d'Eisenstein de poids 4 dans H¹(SL₂(ℤ), V₂). Ψ en est la « fonction de Rademacher », et d₂ est le cobord de Ψ le long de la matrice rationnelle R = A/m = U·diag(1/14, 14)·V.
4. **Loi mod 7** (démontré, preuve écrite au §3 ; calculé 43 578/43 578) : **d₂/240 ≡ 2t − t⁻¹ (mod 7), avec t = zY**.
   Conséquences : d₂/240 mod 7 ∈ {0, ±1}, et d₂ ≡ 0 (mod 7·240) ⟺ zY ≡ ±2 (mod 7).
5. **Négatif** :
   - pas d'obstruction p-adique pour p = 2, 3, 5, 7 ;
   - pas de congruence de d₂ modulo une quantité dépendant de c (N, N′, e, e′, Y, z, n) ;
   - aucune minoration de |d₂| obtenue.
   La non-annulation reste une **conjecture**.

## 1. Réduction de Hecke (question 1)

**Lemme B1 (démontré).** Pour γ ∈ SL₂(ℤ) et f primitif, avec N ≠ 0 et (γf)₂ ≠ 0 :

  Ψ(γf) = Ψ(f) + Q_{Z(γ)}(f) + γ₂₁ / (N·(γf)₂).

*Preuve.* On part de la règle de W, φ(γg) = Q_{Z(γ)}(g e₁) + φ(g), et de la définition Ψ = φ(g) − d/N. Il reste d/N − (γg)₂₂/(γg)₂₁ = γ₂₁(de − bN)/(N·(γf)₂) = γ₂₁/(N·(γf)₂). Ψ est pair en f, car Z(−I) = 0. ∎

**Forme de Smith (calculé, exact).** A = U·diag(2, 392)·V, avec U = (4, 1; 7, 2) et V = (−317, −127; 5, 2), tous deux dans SL₂(ℤ).
On pose y = V f et w = (y₁/14, 14 y₂). Alors f′ = A f/28 = U w.

**Paramétrisation (démontré).** f′ = U w est entier et primitif ⟺ w l'est.
- w est entier ⟺ 14 | y₁ ; on écrit alors y = (14z, Y).
- w = (z, 14Y) est primitif ⟺ pgcd(z, 14Y) = 1.
- y est primitif ⟺ pgcd(14z, Y) = 1.

Explicitement : f = (28z + 127Y, −70z − 317Y) et f′ = (4z + 14Y, 7z + 28Y). Contrôle (calculé, `explore.py`) : 0 désaccord sur tous les c avec N, |e| ≤ 400.

**Théorème B2 (démontré ; calculé exactement).** Pour tout c admissible (on prend Y > 0 grâce à la parité de Ψ) :

  **d₂(c) = 28·[Ψ(z, 14Y) − Ψ(14z, Y)] − 10·(30786 z² + 123355 zY + 165186 Y²)**

  **= 1120·Y²·[196·s₃(z, 14Y) − s₃(14z, Y)] − 10·(2561 z³ + 30786 z²Y + 123355 zY² + 165186 Y³)/Y.**

*Preuve.*
- On applique B1 avec γ = U (à w) et avec γ = V (à f) dans la formule W1.
- La forme quadratique devient Q_tot = 28·(Q_{Z(U)}(w) + Q_{Z(V)}(f)) + det(Y(h)Ef, f′) + 2·det(f, f′), avec Z(U) = (10, 5; −20, −10).
- Le terme rationnel total 28·U₂₁/(14Y·N′) + 28·V₂₁/(N·Y) − E₂₁/(N·N′) **s'annule identiquement** : c'est un calcul symbolique (sympy), qui est une preuve.
- On obtient Q_tot = −10·(30786 z² + 123355 zY + 165186 Y²) (`hecke_sym.py`).
- La seconde forme vient de Ψ(e, N) = e³/(3N) − (5/6)·eN + 40·N²·s₃(e, N) (W). Les termes en eN se compensent. ∎

**Vérification (calculé).**

| Script | Ce qui est vérifié | Résultat |
| --- | --- | --- |
| `hecke.py` | 43 578 points du pkl, \|d₂\| | 0 désaccord |
| `mod7_check.py` | signe identique à `fastd2` | 2000/2000 |
| `hecke_sym.py` | forme s₃ explicite, 300 points tirés au hasard (`hecke_sym.txt`) | 0 échec |

Note sur `hecke_sym.py` : une première version, qui passait par lambdify, était boguée et donnait 300 échecs. Elle a été remplacée par la formule écrite en dur, qui donne 0 échec.

Lecture : avec y = Vc = 14z/Y, on a d₂ = 28·Y²·[196·ψ(y/196) − ψ(y)] + forme quadratique, où ψ(x) = Ψ(e, N)/N². C'est l'analogue, en poids 4, de s(a, 196c) − s(196a, c), comme W l'avait suggéré. Mais ce n'est **qu'un** représentant de la double classe de Hecke T₁₉₆, et non la somme complète. La relation propre de Hecke (valeur propre σ₃) ne s'applique donc pas directement.

U et V ne sont pas canoniques. La forme cubique 2561x³ + 30786x² + 123355x + 165186 (irréductible, discriminant −2²·34469·246442531) dépend de ce choix et n'a pas de sens intrinsèque.

## 2. Partie modulaire et correction polynomiale (question 2)

**Démontré (modulo un théorème classique).**
- Y(g) = y(g)g⁻¹ est un 1-cocycle de SL₂(ℤ) à valeurs dans sl₂ ≅ V₂, pour l'action adjointe.
- Ce n'est pas un cobord. Si Y(g) = gXg⁻¹ − X avec Y(S) = 0, alors X = bS. On aurait Y(T) = b·(1, −1; 0, −1), alors que Y(T) = (½, ½; 1, −½).
- Par Eichler–Shimura, dim H¹(SL₂(ℤ), V₂) = dim M₄ + dim S₄ = 1. La classe de y est donc un multiple non nul de la **classe d'Eisenstein de E₄**, et cette classe n'est pas parabolique.

**Dictionnaire.**
- **Partie « modulaire »** : 40·N²·s₃(e, N). C'est la somme de Dedekind–Apostol, quantité de poids −2 qui vient de la transformation de la série de Lambert G₃(x) = Σ σ₋₃(n)xⁿ, intégrale d'Eichler de E₄ (Apostol 1950).
- **Partie polynomiale** : e³/(3N) − (5/6)·eN. Elle reproduit la partie rationnelle X³ + X⁻¹ − 5X du polynôme des périodes de E₄. En effet, la réciprocité d'Apostol s'écrit eN³·s₃(e, N) + Ne³·s₃(N, e) = −(e⁴ + N⁴ − 5e²N² + 3)/120.
- Le terme 1/(eN) joue le même rôle que le 1/(hk) de la réciprocité de Dedekind. Ψ/N² n'est donc pas, au sens strict, une fonction de x seule : c'est le même phénomène que pour s(h, k).

**Donc** :

  d₂ = 1120·[N′²·s₃(c′) − N²·s₃(c)] + (polynôme/rationnel explicite de W1)

et, sous la forme de Hecke de B2, la seule partie non polynomiale est 1120·Y²·[196·s₃(z, 14Y) − s₃(14z, Y)].

Je n'ai **pas** vérifié numériquement la limite asymptotique de l'intégrale d'Eichler aux rationnels. Son terme constant fait intervenir des sommes cot × ζ(3, ·), donc n'est pas rationnel ; le lien rationnel passe par le cocycle, pas par les valeurs.

Littérature récente directement pertinente : [Tranbarger, *Higher weight generalized Dedekind sums*, arXiv:2512.17139](https://arxiv.org/html/2512.17139v1). Ces sommes sont définies comme intégrales de période de séries d'Eisenstein de poids k contre (Xz + Y)^{k−2}, forment un cocycle dans H¹(·, V_{k−2}) et sont des formes modulaires quantiques de poids 2 − k. Le papier donne une **majoration** en M(a/c)·log²c (M = plus grand quotient partiel), mais aucune minoration ni résultat de non-annulation de différences. La normalisation exacte qui relie leur S_{1,1,4} à notre Ψ reste **à vérifier**.

## 3. Loi mod 7 (question 3, 7-adique)

**Théorème B3 (démontré).** d₂/240 ≡ 2t − t⁻¹ (mod 7), avec t = zY (calcul dans ℤ₍₇₎ ; 240 est une unité 7-adique).

*Preuve.* On part de B2 divisé par 240 :

  d₂/240 = S(z, 14Y)/(84Y²) − (14/3)·Y²·s₃(14z, Y) − C(z, Y)/(24Y),

avec S(z, k) = 2k⁴·s₃(z, k) = Σ_{j<k} j·(2r³ − 3kr² + k²r), où r = zj mod k.

1. **Terme du milieu.** 2Y⁴·s₃(14z, Y) ∈ ℤ et 7 ∤ Y. Le terme est donc 7 fois un entier 7-adique : il est ≡ 0.
2. **Terme cubique.** C ≡ zY² − z³ (mod 7). Donc −C/(24Y) ≡ 2zY − 2z³/Y.
3. **Lemme : S(z, 14Y) ≡ −7Y(z³ + 3z⁻¹)/30 (mod 49).** On pose k = 14Y, donc k² ≡ 0 (mod 49) et 7 | Σ_{j<k} j³.
   - Avec r = zj − kq_j, on obtient A := Σ j·r³ ≡ z³P − 3z²k·Σ j³q_j, avec P = Σ_{j<k} j⁴ ≡ −k/30 (mod 49).
   - Comme k·Σ j³q_j = zP − B, avec B := Σ j³·r, on a A ≡ −2z³P + 3z²B.
   - Par la symétrie j ↔ r (via z̄ = z⁻¹ mod k), B ≡ −2z̄³P + 3z̄²A.
   - En éliminant B, puis en utilisant 7 | P et z z̄ ≡ 1 (mod 7) : A ≡ P(z³ + 3z⁻¹)/4. Enfin S ≡ 2A (mod 49).
   - Contrôle (calculé) : 2 180 cas, 0 échec (`mod7_check.txt`).
4. **Conclusion.** S/(84Y²) ≡ (2z³ − z⁻¹)/Y. En sommant les trois termes, on obtient 2zY − 1/(zY). ∎

Vérification (calculé) : 43 578/43 578 (`mod7.txt`).

**Corollaires (démontré).**
- d₂/240 mod 7 ∈ {0, ±1}. Les valeurs ±2 et ±3 sont impossibles, ce qui démontre l'observation de C.
- |d₂| = 1680 force zY ≡ ±2 (mod 7).
- Pour la conjecture |d₂| ≥ 1680, il resterait à exclure d₂/240 ∈ {0, ±1, ±6}. On suppose ici 240 | d₂, qui est encore seulement **calculé** ; la même technique devrait le démontrer, mais ce n'est pas fait.

**Négatif (calculé, `padic.py`, `explore.py`).**
- d₂ mod 1680 dépend seulement de (z, Y) mod 7. En revanche, d₂ mod 240·49 ne dépend **pas** de (z, Y) mod 49 (1174 classes sur 1751 ne sont pas constantes).
- Dans la classe zéro (zY ≡ ±2), d₂/1680 mod 7 est équidistribué (155 à 186 par résidu).
- Les valuations v₂(d₂/16), v₃, v₅, v₇ décroissent géométriquement, avec un rapport ≈ p, jusqu'à v₇ = 5 et v₂ = 14.

Il n'y a donc pas d'obstruction p-adique pour p = 2, 3, 5, 7 : la piste « anisotrope sur ℚ₇ ou ℚ₂ » est fermée à ce niveau.

## 4. Autres pistes pour la non-annulation (question 3)

- **Congruences modulo une quantité dépendant de c (négatif, calculé, `gcdtest.py`, `primediv.py`).**
  - Pour M ∈ {N, N′, e, e′, Y, z, n = det(f, f′), N ± e}, on trouve des cas où M | d₂.
  - Pour les premiers p > 7 qui divisent M, la fréquence de p | d₂ est celle du hasard. Par exemple pour N : 109 observés contre 99,4 attendus.
  - Aucune congruence de type Dedekind (12k·s ≡ h + h̄ mod k) n'interdit 0.
- **Réel-analytique (négatif, par argument).**
  - d₂ = Y²·G(z/Y), où G a des quasi-singularités en tous les rationnels.
  - Comme min |d₂|/hauteur → 0 (O), aucune borne analytique seule ne suffit : il faut un ingrédient arithmétique.
- **Forme binaire, ternaire ou cubique anisotrope.**
  - B2 écrit d₂ comme une partie quadratique fixe (disc. −5 125 208 759) plus une partie s₃ non polynomiale.
  - Je n'ai trouvé aucune réécriture de d₂ comme valeur d'une forme à coefficients dépendant de c qui soit anisotrope. Piste non aboutie.
- **Réduction la plus précise obtenue.** d₂ ≠ 0 ⟺ pour tous z, Y premiers entre eux et premiers à 14 :

  **196·s₃(z, 14Y) − s₃(14z, Y) ≠ (2561z³ + 30786z²Y + 123355zY² + 165186Y³)/(112·Y³)**

  C'est une **conjecture**, calculée sur 2,2 millions d'orbites (O).
  De plus, le zéro est 7-adiquement confiné à zY ≡ ±2 (mod 7) (démontré).

## 5. Littérature (question 4)

À compléter par une vraie recherche bibliographique.

- Apostol, *Generalized Dedekind sums and transformation formulae of certain Lambert series*, Duke Math. J. 17 (1950) : s_p et transformation de Σ σ₋ₚ(n)xⁿ (cité de mémoire).
- [Tranbarger, arXiv:2512.17139](https://arxiv.org/html/2512.17139v1) : sommes de Dedekind de poids supérieur, cocycle, formes modulaires quantiques de poids 2 − k, majorations ; pas de minoration.
- [Knopp, *Dedekind sums and Hecke operators*, Math. Proc. Cambridge](https://cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/dedekind-sums-and-hecke-operators/B201667B44B5F7F290617017E88E4120) : identités de Hecke pour s(h, k), qui portent sur des sommes complètes sur les classes.
- Sur l'égalité ou les valeurs de sommes de Dedekind : [Girstmair, *On Dedekind sums with equal values*, arXiv:1404.4428](https://arxiv.org/pdf/1404.4428), [*criterion for equality*, arXiv:1304.4716](https://arxiv.org/pdf/1304.4716), et [Lägeler, *The values of Dedekind sums: a proof of Girstmair's conjecture*, arXiv:2612.03767](https://arxiv.org/pdf/2612.03767) (valeurs de 12s(d, c), méthode par quasi-morphisme et multiplicateurs d'eta-quotients).

Tout cela concerne le poids 2 ou des majorations. **Je n'ai trouvé aucun résultat de non-annulation pour des différences de type Hecke de s₃.** La nouveauté éventuelle de B2 et de B3 est à vérifier.

L'approche de Lägeler (quasi-morphisme rendu homomorphisme sur un sous-groupe, puis multiplicateur) semble l'analogue le plus proche à essayer pour B2 : 196·s₃(z, 14Y) − s₃(14z, Y) se lit sur Γ⁰(196). C'est une **suggestion**.

## 6. Fichiers

| Fichier | Rôle |
| --- | --- |
| `hecke.py` / `hecke.txt` | Smith, Z(U), Z(V), formule B2, vérification sur le pkl |
| `hecke_sym.py` / `hecke_sym.txt` | forme symbolique : Q_tot, terme rationnel nul, forme s₃ |
| `explore.py` / `explore.txt` | paramétrisation, valuations, table mod 7 ; écrit `pts_400.pkl` |
| `padic.py` / `padic.txt` | test de dépendance mod p^k |
| `mod7.py` / `mod7.txt` | loi B3 sur le pkl |
| `mod7_check.py` / `mod7_check.txt` | signe ; lemme mod 49 |
| `gcdtest.py`, `primediv.py` (+ .txt) | congruences modulo des quantités dépendant de c (négatif) |
