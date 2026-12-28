# Note 60 — Bibliographie : formule de trace, Λ, reste torique, congruence

> **Archive, 28 décembre 2026.** Recherche faite par un agent Claude. L'article arXiv:2612.37655, noté « non lu » ci-dessous, a été lu depuis : il ne parle ni de nœuds ni de coïncidences. Synthèse : [PRIOR-WORK.md](../../PRIOR-WORK.md).

*28 décembre 2026. Recherche web (WebSearch / WebFetch, 45 appels, un peu plus que les ~40 prévus), plus deux petits contrôles sympy (`check.py`, `check_Q.py`). Complète la note 53 sans la refaire.*

**Avertissements.**
- « NON TROUVÉ » n'est pas une preuve de nouveauté.
- WebFetch rend une réponse d'un petit modèle sur la page, pas la page elle-même. « Lu » veut dire ici « interrogé ainsi ». Les numéros de théorèmes sont à revérifier sur les PDF avant de citer.
- Les parties marquées **[déduction]** sont de moi, pas d'une source. **[mémoire]** : fait classique non vérifié en ligne.

## Verdicts

| | Énoncé | Verdict |
|---|---|---|
| **A** | tr ρ(T P_c) = 2 − J J̄ | **FOUND en substance** (Kanenobu 1989). Formulation q-modulaire : non trouvée. |
| **B** | Λ existe ssi J J̄ = J'J̄' | **PARTIAL.** Algèbre linéaire standard ; le critère équivaut à « même polynôme Q » (Kanenobu 1989). Λ explicite et translation quantique : NOT FOUND. |
| **C** | Jones = dénominateur q d'une autre fraction, reste T(2,p) | **NOT FOUND** |
| **D** | s \| (a−b)ab + a + b | **PARTIAL.** Moitié Jones : Mullins + Dedekind. Énoncé croisé : NOT FOUND. |
| **E** | ⟨S,T^p⟩ gouverne les coïncidences | **NOT FOUND** (le groupe lui-même est classique) |
| **F** | annonce 2024–2026 de coïncidences | **NOT FOUND**, sauf le dépôt du projet ; un article non lu |

## Le point le plus important : J J̄ est le polynôme Q

Kanenobu a établi que, pour un nœud ou entrelacs à deux ponts, le polynôme Q de Brandt–Lickorish–Millett–Ho est une fonction affine de V(t)V(t⁻¹). La forme correcte est

> Q(x) = 2x⁻¹ ( V(t)V(t⁻¹) − 1 ) + 1,  x = −t − t⁻¹.

- **Source** : T. Kanenobu, *Relations between the Jones and Q polynomials for 2-bridge and 3-braid links*, Math. Ann. 285 (1989) 115–124. Lu : notice bibliographique seulement.
- **Formule lue** dans T. Kanenobu, *Jones and Q polynomials for 2-bridge knots and links*, Proc. AMS 110(3) (1990), « Theorem * », qui renvoie à l'article de 1989. L'OCR est abîmé : la constante 2 n'y apparaît pas. Je l'ai rétablie par contrôle : T(2,n) pour n = 2..8 avec la relation d'écheveau de Q, et 4₁ (Q de 4₁ : mémoire), tous exacts (`check_Q.py`).

**Conséquences [déduction].**
1. Le critère J J̄ = J'J̄' dit exactement : **les deux nœuds ont le même polynôme Q**. À écrire tel quel dans l'article.
2. Le théorème principal de Kanenobu 1990 fournit, pour tout N, N ensembles de nœuds à deux ponts de même Q et de Jones distincts d'un ensemble à l'autre. Donc Λ existe entre des nœuds de Jones différents : **l'existence de Λ n'implique pas l'égalité des Jones**, même au miroir près (à contrôler : Kanenobu dit « distincts », je n'ai pas vérifié le miroir).
3. Pour s = 943, les paires 173/196 et 168/332 ont même J J̄ et aussi même Jones à unité ou miroir près (calcul exact, `check_Q.py`). Elles n'illustrent donc pas le point 2.

**Seconde réécriture.** Lawrence–Rosenstein, arXiv:2105.13897, Cor. 7.5 : V V̄ = (2+t+t⁻¹) − (1+t+t⁻¹) a ā. Avec t = −u⁻², cela devient **J J̄ = N₆ Σ Σ̄ − δ²**, avec a = Σ à unité près (40 mots aléatoires, 40 exacts, `check.py`). Donc :
- J J̄ = J'J̄' ⟺ Σ Σ̄ = Σ'Σ̄' ;
- tr ρ(TP_c) = 2 + δ² − N₆ΣΣ̄. C'est la forme hermitienne de Squier.

## A. Formule de trace — FOUND en substance

- **T. Kanenobu, *Examples on polynomial invariants of knots and links. II*, Osaka J. Math. 26 (1989) 465–482, Prop. 5.4.** Interrogé, OCR abîmé.
  - L'article considère des 3-tresses fermées α[0;p,q], bâties sur une 3-tresse α et deux puissances de générateurs.
  - Leur crochet est exprimé par celui de α[0;∞,∞], décrit comme somme connexe de deux entrelacs à deux ponts.
  - Notre formule en est, à la normalisation de la trace près, le cas p = q = 1 [déduction]. À confirmer sur le PDF : l'identification des deux facteurs à K et à son miroir n'est pas dite dans ce que j'ai lu.
  - Kanenobu 1990, Lemme 1 : crochets de clôtures du type α S₁ⁿ α⁻¹, même mécanisme.
- **M. Eisermann, C. Lamm, *A refined Jones polynomial for symmetric unions*, Osaka J. Math. 48 (2011), arXiv:0802.2283.** Interrogé en grande partie.
  - Prop. 1.11 : la spécialisation s = −1 du polynôme raffiné vaut V(K₋)V(K₊), avec K₋ miroir de K₊.
  - Lemme 6.4 et éq. (26) : pour k torsions sur l'axe, le polynôme est affine en ce produit.
  - C'est la même structure « 1 + unité·(V V̄ − 1) ».
- **Preuve d'une ligne dans TL₃ [déduction, contrôlée]** : ρ(T) − u⁻¹ = E est de rang 1, c'est le générateur de Temperley–Lieb. Alors EgE = J̄E, Eg⁻¹E = −J E, donc E(gEg⁻¹)E = −J J̄ E. La preuve de la note 59 est cet argument.
- **S. Bigelow, *A homological definition of the Jones polynomial*, math/0201221 (GTM 4, 2002)** : Jones d'une clôture en plat comme accouplement. Vu dans les résultats de recherche, non lu. Dans math/0012086, l'accouplement (fourchettes et nouilles) sert à la fidélité ; aucune formule pour les 4-plats n'y a été trouvée.
- **Riley** : une paire de paraboliques est classée par la trace du produit [mémoire]. C'est l'analogue classique, mais ses représentations sont celles du groupe du nœud, pas celles de ρ. Articles récents vus en recherche seulement : arXiv:2204.00319, 2002.10792.
- **Non trouvé** dans : Jouteur–Paris-Romaskevich–Thomas (2607.22308), Jouteur–Queffelec (2602.09426), Ovsienko (2609.10999), Elzenaar (2609.29831).

## B. Entrelaceur Λ — PARTIAL

- **Existence** : une paire (E, F) d'opérateurs de rang 1 en dimension 2, de traces fixées et en position générale, est déterminée à conjugaison près par tr(EF). C'est standard (deux projections, Fricke–Vogt, Riley). Un spécialiste dira que le « ssi » est immédiat une fois A connue.
- **Formule explicite** Λ = diag(J̄'Σ, J̄Σ') : NOT FOUND. C'est la normalisation diagonale attendue, donc un lemme utile plutôt qu'un théorème profond.
- **Translation fractionnaire z ↦ z + (p−2)/p quantifiée** : NOT FOUND. C'est la partie la plus originale de B.
  - Jouteur, arXiv:2503.02122 : symétries PGL₂(ℤ) seulement (déjà en note 53).
  - 2607.22308 : Thm 2.8, toute représentation irréductible non abélienne de PSL₂(ℤ) dans PSL₂(ℂ) est conjuguée à une ρ_q ; Cor. 2.10, conjugaison ρ_q ~ ρ_{q⁻¹} de déterminant q²−q+1 (= N₆ à unité près, donc notre Z). Ces entrelaceurs valent pour **tout** le groupe ; ici, il s'agit de sous-groupes. **À surveiller** : l'introduction renvoie les groupes de Hecke ou de Coxeter à un travail à venir.
  - Jouteur–Paris-Romaskevich–Thomas, *Plane geometry of q-rationals and Springborn operations*, arXiv:2603.04295 : homothéties entre q-disques (Thm 6.1, 6.6), q-milieu de deux voisins de Farey (Thm 6.8). Pas de translation rationnelle ni de Jones dans les deux tiers lus. C'est **le voisin géométrique le plus proche**.
  - Ovsienko, arXiv:2609.10999 : birapport q-déformé, invariant sous PSL₂(ℤ), inversé en déterminant −1 (Thm 1.2). Il faudrait regarder si J J̄ s'écrit comme un tel birapport (points fixes de T et P_c) ; question ouverte, non testée.
  - Etingof, arXiv:2508.08440 : équivariance PSL₂(ℤ) et fonctions hypergéométriques ; il utilise l'unitarité du Jones des 4-plats. Rien sur des sous-groupes (100 000 caractères lus sur 187 173).
  - Ovsienko, arXiv:2103.10800 (entiers de Gauss q-déformés) : vu en recherche seulement.
- Commensurateur ou opérateurs de Hecke pour Burau de B₃ : deux recherches, rien de pertinent.

## C. Jones = dénominateur q croisé, reste torique — NOT FOUND

- Kanenobu 1986 (Proc. AMS 97, 158–162 ; résumé lu) : une infinité de nœuds de même Jones. Kanenobu 1990 : nœuds à deux ponts de même Jones. Lawrence–Rosenstein : Thm 6.5, 6.8, 7.10. Tout cela porte sur des coïncidences **Jones–Jones**.
- Aucune source trouvée n'égale un Jones et un dénominateur q d'une **autre** fraction, ni ne fait apparaître T(2,p) comme reste d'une telle égalité.
- Fragilité : développer une région de p demi-tours fait toujours sortir [p] et des termes de type T(2,p). Le reste torique peut donc sembler naturel à un expert ; le contenu est dans l'annulation de la seconde coordonnée.
- **Conséquence gratuite [déduction]** : si J_a = u⁻¹Σ_b, alors J_bJ̄_b = N₆J_aJ̄_a − δ². Toute coïncidence JS relie donc aussi les polynômes Q des deux nœuds.
- Lickorish–Millett sur les entrelacs rationnels : non consulté.

## D. Congruence — PARTIAL

- **D. Mullins, *The generalized Casson invariant for 2-fold branched covers of S³ and the Jones polynomial*, Topology 32 (1993), DOI 10.1016/0040-9383(93)90029-U.** Lu : recension. L'invariant de Casson–Walker du revêtement double est déterminé par Jones et la signature. K. Ishibe (Osaka J. Math. 34, 1997) cite la formule et précise que c'est par V′(−1) (Prop. 1.7).
- Notre u = 1 est t = −1. Pour un nœud à deux ponts, le revêtement est L(s,a), et son invariant est essentiellement une somme de Dedekind [mémoire : Walker].
- 12·s·s(a,s) ≡ a + a* (mod s) : classique (Rademacher) [mémoire] ; vérifié pour 1085 couples, s < 60.
- Donc « a + a* mod s se lit sur la dérivée de Jones » est **connu en substance**. La moitié b − b* (dérivée du dénominateur q) et l'énoncé croisé n'ont pas été trouvés. Lawrence–Rosenstein ne donnent aucune condition par dérivée (selon la lecture faite).
- La preuve du projet par la barre est élémentaire et n'a pas besoin de cela, mais Mullins doit être cité.

## E. Groupe ⟨S, T^p⟩ — NOT FOUND

- Le groupe est classique : type de Hecke, produit libre, indice infini pour p ≥ 3 [mémoire].
- W. Jang, D. Yi, arXiv:2512.20524 : orbites de rationnels sous deux paraboliques, « orbit test ». Ni nœuds ni q-rationnels dans le corps du texte. Utile pour l'inclusion conjecturée A_p ⊂ H·∞ ∪ H·(1/p).
- Lee–Sakuma, groupes de Heckoid et entrelacs à deux ponts (arXiv:1205.4631, 1206.4258) : vus en recherche seulement. Lien réel entre ces deux mondes, sans Jones à ma connaissance.
- Aucun lien trouvé entre ce groupe et des coïncidences de polynômes.

## F. Articles 2024–2026 — NOT FOUND

- Seul résultat : le dépôt GitHub `cedrati/jones-rational-coincidences` (le projet lui-même).
- Interrogés sans rien trouver sur ce point : 2607.22308, 2603.04295, 2602.09426, 2609.10999, 2609.29831, 2605.31333 (partiel), 2508.08440 (partiel).
- **Non lu** : *A Stern–Brocot index for q-deformed rationals*, arXiv:2612.37655, décembre 2026. Deux essais, limite de débit du service de lecture. **À lire avant toute annonce.**

## À citer

1. **Kanenobu** 1989 (Math. Ann. ; Osaka J. Math. 26) et 1990 (Proc. AMS) — indispensable, absent du README doré.
2. **Lawrence–Rosenstein**, avec le Cor. 7.5.
3. **Eisermann–Lamm** (unions symétriques).
4. **Mullins** 1993.
5. **Squier** 1984 ; **Jones** (Temperley–Lieb) ; **Riley**.
6. **Morier-Genoud–Ovsienko** ; **Jouteur** ; **Jouteur–Paris-Romaskevich–Thomas** (les deux articles) ; **Morier-Genoud–Ovsienko–Veselov**.
7. Brandt–Lickorish–Millett et Ho pour Q [mémoire].

## Faits classiques utilisés

Relation EgE = c(g)E dans TL₃ ; Fricke–Vogt ; unitarité de Burau (Squier) ; formule Q ↔ V V̄ (Kanenobu) ; J = n en t = −1 (déterminant) ; Schubert ; Mullins–Walker et sommes de Dedekind ; groupes de type Hecke.

## Estimation franche (avis, pas mesure)

| Énoncé | Probabilité que ce soit déjà connu |
|---|---|
| A | ~95 % en substance |
| B, critère d'existence | ~85 % (corollaire de A et d'algèbre linéaire) |
| D, moitié Jones | ~85 % ; énoncé croisé ~25 % |
| B, translation fractionnaire quantique | ~20 % |
| C | ~10–15 % |
| E, comme mécanisme | ~10 % |

**Le plus probablement connu : A.** L'article ne devrait pas être organisé autour de la formule de trace comme nouveauté. Les candidats solides sont **C** et le mécanisme **translation fractionnaire + ⟨S,T^p⟩**.

## Trois spécialistes

1. **Taizo Kanenobu** — juge direct de A, B et du critère par Q.
2. **Ruth Lawrence** — coïncidences de Jones, forme V V̄.
3. **Perrine Jouteur** — symétries q-modulaires, B et E (à défaut : Morier-Genoud ou Ovsienko).
