# Agent S : la structure de l'ensemble des sols

Rien n'a été modifié dans `/home/claude/golden-heart-theorem`. Tout le travail est dans `/tmp/agents/S`.

Notations. *E* est l'ADN, *h* = *EW*, *M* = ρ(*h*)*K*₀ − *I*, *R* = (*E* − *I*)/*m*, *v_c* = ρ(*g*)*e*₁ avec *c* = *g*·∞, et Γ = SL₂(ℤ). On note S(*E*) = {*c* : *M v_c* ∝ *v_{Rc}*}, l'ensemble des sols.

## Résumé

1. **Il n'y a pas de loi de congruence ni de loi quadratique.** Le nombre de sols de dénominateur ≤ *X* croît comme *X*^{1,0…1,5}. C'est le comportement de l'orbite d'un groupe mince (d'indice infini). Pour un sous-groupe d'indice fini, on aurait *X*². (CALCULÉ)
2. **Chaque sol porte un invariant, une moitié.** *M v_c* = λ_c · *v_{Rc}*, avec λ_c ∈ {*x*, *x̄*} : c'est une des deux moitiés du palindrome, au signe et à une puissance de *u* près. C'est vérifié sur 161 classes. Une classe ne réalise jamais qu'une seule paire {*x*, *x̄*}, même quand le palindrome a 4 facteurs. (CALCULÉ ; PROUVÉ pour les jumelles, où *x* est irréductible : λ divise *x x̄* et λ(1) = ±*m*.)
3. **Reformulation (PROUVÉ).** Si *c* est un sol avec λ_c = *x*, alors [*c*]_q ≡ ξ_x (mod *x*). Ici ξ_x est la droite noyau de *M* modulo *x*, et [*c*]_q = *v_c* est le q-rationnel. Donc S_x ⊂ F_x, où F_x est la **fibre** de l'application *c* ↦ [*c*]_q mod *x*. Cette fibre est **une seule orbite** du groupe Σ = Stab_Γ(ξ_x). De plus, Stab(ξ_x) = Stab(ξ_x̄).
4. **Mais une fibre ne contient pas que des sols (CALCULÉ).** Dans presque toutes les classes fertiles, la fibre contient aussi des points qui ne sont pas des sols : en général 5 à 10 % des points de la fibre à dénominateur ≤ 1000, et 11 sur 16 pour les points de la classe 111 trouvés par la recherche bidirectionnelle (point 7).
5. **Les jumelles.** Leur fibre n'est **pas vide**. Pour (1,9,11,2,2), avec *E* = (−575,−232,−518,−209), le point *c* = −1137/6229 vérifie exactement *M v_c* ≡ 0 mod *x* (sympy), mais ce n'est **pas** un sol. Pour la rotation miroir (classe 110), le point correspondant est 6773/3955. Leur groupe Σ est non élémentaire : il contient deux hyperboliques de trace 34 d'axes différents, toutes deux dans le groupe tordu *G_E*.
6. **Pas d'algorithme de décision.** Je n'ai **pas** trouvé d'algorithme de décision. La structure ramène la question à un problème d'orbite pour un groupe mince (Burau spécialisé en une racine de la moitié), qu'aucune méthode connue ne décide. Le point 4 empêche de conclure « la fibre contient un non-sol, donc stérile ».
7. **Un nouvel outil de recherche.** Il y a une recherche bidirectionnelle (« meet-in-the-middle ») dans le graphe de Schreier de ξ. Elle explore par **longueur de mot** et non par dénominateur, donc une autre région que `s3`. Pour les jumelles, avec 10⁶ sommets de chaque côté (mots d'environ 80 lettres), elle ne trouve qu'un seul point de la fibre, −1137/6229, qui n'est pas un sol. **Aucun sol.**

## 1. Données

- `s4.c`, une copie modifiée de `s3.c`, liste **tous** les sols de dénominateur ≤ *N* dans la fenêtre |*c*| ≤ *W*. Sorties :
  - `sols.txt` : 166 classes fertiles, dénominateur ≤ 3000, |*c*| ≤ 3 ;
  - `sols28w60.txt` : écart 28, |*c*| ≤ 60 ;
  - `sols28_30k.txt` : 5 classes de l'écart 28, dénominateur ≤ 30 000.
- Nombre de sols, à |*c*| ≤ 3 et dénominateur ≤ 3000 (puis ≤ 30 000 entre parenthèses), pour l'écart 28 :
  - (1,27,27) : 235 ;
  - (1,4,8,3,5) : 13 (92) ;
  - (1,5,3,8,4) : 11 (112) ;
  - (2,2,5,5,5) : 45 (472) ;
  - (1,1,1,2,1,2,1,2,6) : 27 (287) ;
  - (1,1,1,6,2,1,2,1,2) : 136 (1595).
- Élargir la fenêtre à |*c*| ≤ 60 n'ajoute presque rien : les sols se concentrent dans |*c*| ≤ 3.
- Croissance (fichier `growth.txt`, comptes à *X* = 375, 750, 1500, 3000) : un facteur de 2,1 à 2,8 par doublement. Les écarts *m* = 1 et 2 sont triviaux : tout est sol.
- Congruences : la seule congruence visible est celle déjà imposée par (*E* − *I*)*c* ≡ 0 mod *m*. Les dénominateurs des positions relatives *g*₁⁻¹*c*₂ entre deux sols sont tous des multiples de *m*.

## 2. Symétries de S(*E*)

- **(PROUVÉ) Équivariance.** S(*kEk*⁻¹) = *k*·S(*E*) pour *k* ∈ Γ. En effet, ρ(*h*′)*K*₀ = ρ(*k*)ρ(*h*)*K*₀ρ(*k*)⁻¹ par la règle ρ(*g̃*)*K*₀ = *K*₀ρ(*g*). Les rotations d'un mot donnent donc des ensembles de sols conjugués.
- **(PROUVÉ) Le groupe tordu agit.** *G_E* = {*p* ∈ Γ : *RpR*⁻¹ ∈ Γ et *M*ρ(*p*) ∝ ρ(*RpR*⁻¹)*M*} préserve S. Il contient *E*², car ρ(*h*)*K*₀ commute à ρ(*E*²).
- **(PROUVÉ, par l'étape 2 de la germination après conjugaison) Paraboliques.** Si *c* est un sol, le parabolique primitif *P_c* = *gTg*⁻¹ est dans *G_E*. Réciproquement, si *P_c* ∈ *G_E*, alors *M v_c* est un vecteur propre de ρ(*RP_cR*⁻¹), donc *c* est un sol, ou bien *M v_c* est le second vecteur propre. Ce cas n'a pas été tranché.
- **(CALCULÉ) *E* agit aussi** (déterminant −1, il échange *x* et *x̄*). Sur des milliers d'images vérifiables par *E*^{±1} et *P_c*^{±1}, aucune exception.
- **Petits éléments de *G_E*.** Pour (1,27,27), les petits éléments sont les *L^k* = (1,0;*k*,1), le parabolique en 0. Dans ce cas, S = orbite de 0 sous ⟨*E*, *L*⟩, et les 470 sols forment une seule composante. Même chose pour (2,2,5,5,5), avec *P*_{5/2}. Pour les autres classes, l'union-find dans la boîte (`comp.py`) laisse de nombreuses composantes, même à 30 000 : les connexions passent hors de la boîte.

## 3. L'invariant λ et la fibre

- `lam.py` calcule λ_c exactement, en polynômes de Laurent. Résultat dans `lamall.txt` : 161 classes avec exactement 2 valeurs, *x* et *x̄* (miroir l'une de l'autre), et 3 classes à un seul sol connu.
- **(PROUVÉ)** Si λ_c = *x*, alors *M v_c* ≡ 0 mod *x*. Donc [*c*]_q ≡ ξ_x dans P¹(ℤ[*u*^±]/(*x*)).
  - Conséquence 1 : deux sols de même λ ont une position relative dont le q-dénominateur est divisible par λ. C'est vérifié par `rel.py`.
  - Conséquence 2 : |Rés(λ, qdén(*c*))| est constant sur S_λ.
- **(PROUVÉ)** La fibre F_x = {*c* : [*c*]_q ≡ ξ_x} est une seule orbite de Σ = Stab_Γ(ξ_x), car c'est la fibre d'une application d'orbite équivariante.
  - Le miroir *F* = (1,−δ;δ,1) donne Stab(ξ_x) = Stab(ξ_x̄), si *F* est inversible modulo *x̄*.
  - Pour *p* ∈ Σ, *N_p* = *M*ρ(*p*)*M*⁻¹ est dans SL₂(ℤ[*u*^±]) (si *x* et *x̄* sont premiers entre eux).
  - *G_E* = {*p* ∈ Σ : *N_p* ∈ ρ(Γ)·unités}.
- **(CALCULÉ) Σ ≠ *G_E* en général.** Pour les classes 67, 74, 76, 90 et 138 (palindrome à 2 facteurs), la boîte ≤ 400 contient des éléments de Σ hors de *G_E* (scripts `sigtest.py`, `diag.py`).
- **(CALCULÉ) La fibre contient plus que les sols.** Le programme `fiberc.c` balaie, pour toutes les classes jusqu'au dénominateur 1000, tous les candidats de la congruence (`fiball.txt`).
  - Aucun sol n'est hors de la fibre.
  - Mais des points de la fibre qui ne sont pas des sols existent dans la plupart des classes fertiles : par exemple classe 2 : 13 sur 488 ; classe 3 : 977 sur 13 596 ; classe 112 : 1 sur 6.
  - Jusqu'au dénominateur 600, sur les classes 111, 113, 114, 115, 108, 2, 9, 40 et 75, il n'y avait aucune exception. Les exceptions apparaissent plus loin.

## 4. Les jumelles

- **Le groupe Σ.** `stabc.c` énumère Γ jusqu'aux coefficients ≤ 3000 (43,8 millions de matrices). Pour (1,9,11,2,2), on trouve 10 éléments non triviaux, tous dans *G_E* (vérifié pour les 10) :
  - (−86,−21,213,52), de trace −34 ;
  - (1408,−1563,1299,−1442), de trace −34, avec le même discriminant 1152 = 2·24², mais un autre axe ;
  - des éléments de traces 1198, 1938 et 3134.
  - Il n'y a aucun parabolique. D'après un graphe de Stallings pour ℤ/2 ∗ ℤ/3 (`stall.py`), ⟨les deux éléments de trace 34⟩ est libre sans parabolique. Ce test n'est pas discriminant : les hyperboliques seules de la classe fertile 111 n'en ont pas non plus.
  - Pour (1,2,2,11,9), on trouve *A* = (−2,3,21,−32), de trace −34, et *A*².
- **La fibre est non vide.** La recherche bidirectionnelle (`mitm.py`, `mitm2.py`) dans le graphe de Schreier de Γ·ξ modulo un grand premier, en deux racines, trouve −1137/6229 pour (1,9,11,2,2). La vérification exacte (sympy) donne *M v_c* ≡ 0 mod *x* pour la moitié 1, et ce n'est pas un sol.
  - Ce point vérifie bien la congruence modulo 28 avec pgcd 28. Il est sous la borne 100 000 de la recherche `s3`, ce qui confirme qu'il n'est pas un sol.
  - Son image *E*·*c* = 791353/712895 est dans la fibre de l'autre moitié, et ce n'est pas un sol non plus.
  - `fiberc` jusqu'à 8000 : c'est le **seul** point de la fibre pour chaque jumelle (6773/3955 pour la classe 110).
  - À titre de comparaison, la même recherche sur la classe 111, avec seulement 2·10⁵ sommets de chaque côté, trouve 16 points de la fibre, dont 5 sols. Pour la jumelle, avec 10⁶ sommets, elle n'en trouve qu'un, qui n'est pas un sol.
- **Ce qu'on ne peut pas conclure.** Si l'on avait Σ = *G_E* pour les jumelles, l'être-sol serait constant sur la fibre (une seule Σ-orbite), et le point −1137/6229 **prouverait** que les jumelles sont stériles. Ce serait une preuve conditionnelle très propre, et c'est la piste à creuser. Les 10 éléments de Σ trouvés sont tous dans *G_E*, mais Σ = *G_E* est faux pour d'autres classes, et Σ n'est pas connu par générateurs. C'est donc une **CONJECTURE** : Σ_jumelles = *G_E*, d'où l'absence de sol.

## 5. Conclusion honnête

- **Ce qui est obtenu.** Une description exacte et finie :
  - S = S_x ⊔ S_x̄ ;
  - *E* échange les deux parties ;
  - chaque S_λ est une réunion de *G_E*-orbites dans une seule Σ-orbite, la fibre ;
  - toute la question est concentrée dans l'écart entre Σ et *G_E*, c'est-à-dire dans le fait que *N_p* soit ou non dans ρ(Γ).
- **Ce qui n'est pas obtenu.**
  - Une borne sur le plus petit sol.
  - Un critère fini.
  - Une prédiction de la position d'un sol des jumelles.
- **Ce qui serait décisif, en une seule étape.** Montrer que, pour les jumelles, tout *p* ∈ Σ vérifie *N_p* ∈ ρ(Γ). Ou bien trouver un élément de Σ \ *G_E* qui envoie −1137/6229 sur un sol.

## Fichiers (`/tmp/agents/S`)

- **Recherche des sols :**
  - `s4.c` : liste de tous les sols ;
  - `fiberc.c`, `fibprep.py` : balayage de la fibre et des sols ;
  - `stabc.c`, `stabprep.py` : éléments de Σ.
- **Groupes et invariants :**
  - `tw.py`, `ptest2.py` : test d'appartenance à *G_E* ;
  - `lam.py`, `lamall.py`, `halfx.py` : λ exact et moitiés ;
  - `mitm.py`, `mitm2.py`, `recon.py` : recherche bidirectionnelle ;
  - `stall.py` : graphes de Stallings ;
  - `comp.py`, `red.py`, `uf.py`, `rel.py`, `verA.py`, `twinw.py`, `sigtest.py`, `diag.py`.
- **Données :** `sols.txt`, `sols28w60.txt`, `sols28_30k.txt`, `growth.txt`, `lamall.txt`, `fiball.txt`, `sigtest.txt`, `stab_*_*.txt`.
