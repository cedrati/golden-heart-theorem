# Piste A : obstruction arithmétique pour les « jumelles » (1,9,11,2,2) / (1,2,2,11,9), écart 28

**Conclusion : NÉGATIVE.** Je n'ai trouvé aucune obstruction arithmétique, ni dans l'ordre O, ni locale, ni en combinant x et x̄.
Tous les tests ci-dessous sont passés **aussi bien** par les jumelles que par les classes fertiles d'écart 28, avec des proportions identiques.
Aucun résultat n'est présenté comme nouveau.

Code : `/tmp/agents/A/*.py`. `base.py` construit N (M en q, conjuguée par diag(u,1)) et les deux moitiés.
Rien n'a été modifié dans le dépôt.

## 0. Normalisations (CALCULÉ)
- On passe en q en posant w = diag(u,1)·v. Les générateurs deviennent, à une puissance de u près, T̃=(q,q;0,1) et S̃=(0,-q;1,0), à coefficients dans Z[q^±].
  Dans ce cadre, le scalaire de la coïncidence est ±q^j.
- det N = q^-13 · x · x̄ ; les deux moitiés sont de degré 13 et irréductibles.
- Moitié « x̄ » des classes fertiles, trouvée avec c issu de `cusp_search` :
  - indice 1 pour (1,4,8,3,5) ;
  - indice 0 pour (1,5,3,8,4), (2,2,5,5,5), (1,1,1,2,1,2,1,2,6) et (1,1,1,6,2,1,2,1,2).
  - Pour les jumelles, j'ai testé les deux affectations.

## 1. Ordre, Picard, conducteur : piste morte (PROUVÉ)
- Pour les deux moitiés, `nf.index = 1`. L'ordre O = Z[q,q^-1]/(P) est donc **maximal**.
  Le facteur 7² du discriminant du polynôme est un vrai 7² de disc(K), car 7 est ramifié : 7 = 𝔭1 · 𝔭² · 𝔭8.
  Conducteur trivial, Pic(O) = Cl(O_K).
- Cl(O_K) = 1, **certifié sans GRH** par `bnfcertify` = 1 pour les deux corps. Signature (1,6), donc unités de rang 6.
- Conséquence (PROUVÉ) : soit I l'idéal fractionnaire engendré par les coordonnées d'un vecteur du noyau. La droite noyau de N mod x̄ contient un vecteur unimodulaire de O² si et seulement si I est principal (car O est de Dedekind). Ici I est principal : il n'y a aucune obstruction de type Picard.

## 2. Structure hermitienne et relation x / x̄ (PROUVÉ symboliquement, CALCULÉ)
- ρ préserve, à l'involution σ : u→1/u près, la forme H = (1, 1/δ ; -1/δ, 1). Elle est unique à scalaire près (calcul sympy).
  En q, l'identité devient σ(w_c)^T G w_c = q−1 pour tout c, avec G = (q−1, q ; −1, q−1). Vérifié sur plusieurs c.
- **M est une H-similitude** : M^{σT} H M = det(M)·H. Vérifié symboliquement pour les jumelles et pour (1,4,8,3,5) ; en q, σ(N)^T G N = det N · G.
  C'est la structure qui sous-tend le critère « t négatif ». Elle n'impose donc aucune contrainte nouvelle.
- Res(x, x̄) = ±2³·7 pour les jumelles **et** pour les 5 classes fertiles testées. Les deux moitiés n'ont en commun que le premier (q−1) au-dessus de 2 et de 7.
  Les conditions qui lient c et c' ne vivent donc qu'en 2 et en 7.
- **Condition croisée (idée 3), CALCULÉ.** On écrit N ≡ α β^T mod x, avec α unimodulaire, et on note κ le générateur unimodulaire du noyau mod x̄.
  - L'identité hermitienne donne ℓ2 := σ(G)σ(κ) ∝ β. La preuve utilise adj N = tr N − N et σ(tr N) = tr N.
  - On en déduit une condition nécessaire : r·x̄/(q−1) ∈ O_K^*, où r = ℓ2/β.
  - Résultat : cette quantité est une unité (norme ±1, entière) pour les deux affectations, chez les jumelles comme chez les 7 classes testées.
  - Il reste seulement une relation λ·σ(μ) = τ (unité fixe) entre l'unité de v_{c'} mod x et celle de v_c mod x̄. Elle n'est pas obstructive en soi.

## 3. Tests locaux (tous CALCULÉ, aucune obstruction)
- **Orbite projective de ∞ mod 𝔭**, pour 𝔭 de degré 1 avec p < 2000 : environ 2000 premiers par moitié.
  L'action de ⟨T̃,S̃⟩ sur P¹(F_p) est toujours transitive, donc le point noyau et le point image sont toujours atteints.
- **Paires de premiers de même caractéristique** (p < 120) : quand les racines r et 1/r se correspondent par σ, l'orbite jointe est le complémentaire d'une « diagonale tordue », de taille p(p+1).
  Les conditions (= noyau en 𝔭|x̄, ≠ noyau en 𝔮|x) restent toujours satisfiables.
- **Racines de l'unité u d'ordre 1, 2, 3, 4, 5, 6, 8, 10** (images finies), avec le lien c' = Rc :
  - les 33 candidats c testés satisfont M v_c = ±u^j x̄ v_{c'} exactement, pour les jumelles comme pour (1,4,8,3,5) ;
  - un témoin avec un c' faux échoue (en u d'ordre 3, 5, 6, 10).
  C'est donc une identité automatique, sans pouvoir discriminant.
  Les résultants avec Φ_n, n ≤ 40, ne font apparaître aucun petit premier spécial hormis 2, 7, 13, 17, 19 ; en degré 1, ils sont couverts par le test d'orbite.
- **7-adique au premier (7, q−1)**, condition complète liée à c', y compris le scalaire ±u^j :
  - modulo 7² (monde u, places u ≡ ±1), le résultat ne dépend que de (a,b) mod 49 (testé avec 4 relevés par classe) ;
  - 42 classes sur 252 passent, **la même proportion** pour les jumelles (les deux affectations) et pour (1,4,8,3,5) ;
  - au-delà, l'application c ↦ [v_c] mod 7³ n'est **pas** déterminée par c mod 7³ (conflits observés). On sort du cadre congruence et il n'y a plus de test fini ;
  - le c connu de (1,4,8,3,5) passe bien modulo 7³ (calibration).
- **2-adique** (monde q, places θ ≡ 1 de x̄ et de x) :
  - modulo 2⁵ : 32 classes sur 128 passent, même proportion partout, sans conflit entre relevés ;
  - modulo 2⁸ : passent 433 classes sur 8192 pour les jumelles (affectation 0), 458 (affectation 1), et 444 ou 441 pour (1,4,8,3,5), mais il y a environ 370 conflits entre relevés : ce n'est plus une condition de congruence ;
  - calibration : le c connu de (1,4,8,3,5) passe modulo 2⁶.
- Le 7-adique complet modulo 7³ avec énumération mod 343 n'a pas fini en 25 min ; je l'ai abandonné.

## 4. Analyse
Comme O est maximal, principal et que Res(x, x̄) = ±2m, toutes les conditions locales se réduisent :
- au noyau dans O_K̄ ;
- à l'image dans O_K ;
- aux premiers au-dessus de 2 et de 7.

Au niveau congruence (7², 2⁵), ces conditions sont satisfaites avec la même densité que pour les classes fertiles. La partie « croisée » x/x̄ est automatique grâce à la similitude hermitienne.

Au-delà, l'application c ↦ v_c mod 𝔭^k cesse d'être de congruence : le sous-groupe noyau est non congruence, comme le sont les termes de type Dedekind–Rademacher. Aucune obstruction finie de ce type ne semble donc possible.

Ce qui reste est un problème d'appartenance : la droite noyau κ ∈ P¹(K̄) est-elle dans l'orbite de ∞ sous ρ_θ(SL2 Z), avec en plus le lien c' = Rc ? Ce problème est de nature « diophantienne/dynamique » et non « arithmétique de corps ».

Remarque : pour (1,27,27), la coïncidence connue fait intervenir s = 21169 avec un c de taille comparable. L'absence de solution jusqu'au dénominateur 10⁵ n'est donc qu'un indice faible.

Une piste plus prometteuse qu'une obstruction serait de **localiser c** : déterminer κ à une place complexe ou réelle de K̄ et inverser numériquement c ↦ [v_c](θ). Je ne l'ai pas fait.
Attention : aucune racine de P n'est réelle positive, ni sur le cercle unité. P n'a qu'une racine réelle, négative.

Statut : aucune obstruction arithmétique n'est trouvée. Les pistes (1), (2), (3) et (4) sont épuisées au niveau congruence ; (1) est réfutée de façon PROUVÉE.
