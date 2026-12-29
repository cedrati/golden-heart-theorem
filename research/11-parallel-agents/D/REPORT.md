# Audit critique (agent D, « avocat du diable ») : sol, classes, recherche, stérilité

Le dépôt `/home/claude/golden-heart-theorem` a été lu sans être modifié (`git status` est vide). Tous les scripts sont dans `/tmp/agents/D/`. J'ai écrit une implémentation **indépendante** de ρ, de M, des classes et des tests (`lib.py`), sans réutiliser le code du dépôt, sauf `s3.c`, que je teste lui-même.

## Verdict global

Le cadre logique (sol ⇔ coïncidence, classes, conditions nécessaires) **tient** : je n'ai trouvé aucune faille qui change un statut. Il peut céder à trois endroits, qui touchent l'énoncé du résultat, pas sa logique :
1. **FAILLE RÉELLE (couverture)** : la recherche jusqu'à 100 000 ne porte que sur (1,9,11,2,2). Le miroir (1,2,2,11,9) n'y a pas été soumis. La symétrie miroir des statuts est seulement empirique. Je l'ai cherché jusqu'à 40 000 (5 rotations) : rien.
2. **FAILLE POSSIBLE (formulation)** : « aucun sol jusqu'au dénominateur 100 000 » veut dire en fait « |c| ≤ 3 dans chacune des 5 rotations ». C'est complet à la limite N → ∞, mais pas borne par borne pour toutes les fractions.
3. **FAILLE RÉELLE (rédaction, §9)** : la phrase « les classes exclues par les idéaux ont toutes un point où le miroir force M = 0, ce qu'il ne fait pas » est fausse pour 7 des 16 classes. Or l'heuristique « si les jumelles sont stériles, la raison est au centre » repose sur cette phrase.

Enfin, le statut OUVERT est honnête. Aucune borne a priori sur la hauteur du sol n'existe, donc la « stabilité » est un indice et non une preuve.

---

## 1. La notion de « sol » : PAS DE FAILLE

* **Lean.** J'ai compilé `/tmp/agents/D/lean/T.lean`. `dna_iff`, `ML_conj`, `two_conditions`, `sterile_zero` et `sterile_norm` n'utilisent que `propext`, `Classical.choice` et `Quot.sound`. `dna_iff` porte sur les `Word` (groupe libre), sans hypothèse sur s : s ≤ 2 et s pair (entrelacs) sont donc couverts.
* **Énoncé par classe.** « Une classe est fertile ⇔ M v_c ∝ v_{c'} » est un corollaire de deux lignes de `dna_iff` et de `ML_conj`. Il n'est pas formalisé en un seul énoncé, mais la déduction est immédiate. Toute proportionnalité sur Q(u) donne un multiple laurentien, parce que v_{c'} est unimodulaire.
* **Unités ±u^k.** Σ(B T^n) = u^n Σ(B) et la première colonne ne change pas ; J(−A) = −J(A). Toute égalité à unité près se ramène donc exactement à J(A) = u⁻¹Σ(B), **avec les mêmes a et b**. Le script `coinc.py` le fait sur les 166 lignes de `coincidences.tsv`.
* **Classe bien définie.** Le changement (A,B) → (AT^n, BT^{-n}) donne h ↦ T^n h L^{-n}, qui reste dans la classe : vérifié à la main.
* **Miroir et normalisations de J.** Pour les 1 422 paires (a,s), s < 40 : Σ̄(b/s) ∝ Σ(−b/s) et J̄(a,s) ∝ J(−a,s), sans exception (`mirror.py`). Les coïncidences « miroir » (J̄ = Σ, J = Σ̄, ou les deux) sont donc des coïncidences ordinaires d'autres matrices, déjà recensées.
* **Convention de variable.** J correspond à Jones avec t = −u² : vérifié sur le trèfle, le 4₁ et le 5₁, au miroir et à une unité près. C'est la seule convention possible, car Jones alterne en signe alors que Σ est positif.
* **Conclusion.** Une coïncidence de la classe des jumelles ne peut pas échapper au critère.

## 2. Le recensement des classes : PAS DE FAILLE

* **Recensement refait** (`census.py`) avec une canonicalisation indépendante : la période de la fraction continue du point fixe attractif, puis la puissance qui donne la trace m².
  * Je trouve 1 309 classes. Il n'y a ni manque, ni surplus, ni doublon par rapport à `classes.tsv`.
  * Pour det = −1, les classes sous SL₂(ℤ) et sous GL₂(ℤ) coïncident, puisque E centralise E. La conjugaison tordue est donc bien la conjugaison de hW.
* **Les 166 coïncidences revérifiées** (`coinc.py`) avec mon propre ρ en polynômes de Laurent exacts :
  * chacune est une vraie coïncidence à unité près ;
  * h = B⁻¹A(ST)⁻¹ donne tr(hW) = −m² ;
  * sa classe est bien la classe GIVES annoncée ;
  * on obtient 166 classes distinctes, soit exactement les 166 GIVES.
* **Les jumelles** sont deux classes distinctes l'une de l'autre et de toute classe fertile. Le miroir correspond à la transposée : la rotation 1 du miroir vaut Eᵀ de la rotation 0.

## 3. La recherche jusqu'à 100 000

**Filtre pgcd(p,q) = m exactement : imposé, pas trop strict.** Si M v_c = z v_{c'}, alors z = x̄ et, en u = 1, |z(1)| = |x(1)| = m. C'est une condition prouvée. Contrôle : ma force brute sans aucun filtre (`brute.py`, `cmp.py`, 25 rotations de 8 classes fertiles, N ≤ 60) retrouve exactement le premier sol de `s3` dans chaque cas. Elle ne trouve aucun sol avec pgcd ≠ m.

**Normalisations (signes, puissances de u) : PAS DE FAILLE.** Le test est un déterminant croisé, invariant par unité. Une évaluation en deux points aléatoires de F_p ne peut pas produire de faux négatif.

**Sol planté : PAS DE FAILLE.** Script `planted.py` et `planted2.py`. J'ai conjugué E par un g aléatoire, de sorte que le sol connu parte à un dénominateur de 2 900 à 11 000. Les entrées de E' allaient jusqu'à 3,9·10⁹ (pas de débordement).
* Sur 12 essais (m = 6, 10, 27, 28), `s3` retrouve 5 fois le sol planté exact et 7 fois un autre sol de dénominateur plus petit.
* Il ne l'a jamais raté.
* `s4` (variante hors fenêtre) retrouve aussi un sol translaté hors fenêtre (−146/3).

**Fenêtre |c| ≤ 3N : complète à la limite, pas borne par borne → FAILLE POSSIBLE (formulation).**
* Pourquoi elle suffit à la limite : g = (hW)² stabilise h, donc S(h) est invariant par E². Pour la rotation 0, les deux points fixes de E (≈ 1,110 et −0,4035) sont dans (−3,3). La fenêtre contient donc un domaine fondamental de ⟨E²⟩ sur chacun des deux arcs, et toute orbite de sols y a un représentant.
* Mais un sol de petit dénominateur avec |c| > 3 peut n'y apparaître qu'avec un dénominateur multiplié par environ λ² ≈ 6·10⁵. Il n'est pas forcément rattrapé par une autre rotation.
* Je l'ai comblé partiellement avec `s4.c` : N ≤ 400 et 3N < |e| ≤ 400 000, pour les 10 rotations des deux jumelles. Rien trouvé (`outside.out`).

**Les deux jumelles : FAILLE RÉELLE (couverture).**
* `far_search.sh`, `data/far_search_100000.txt` et `deep*.txt` ne contiennent que (1,9,11,2,2). Les « 1,56 milliard de candidats » ne concernent qu'une classe sur deux.
* Le statut identique du miroir n'est pas démontré : je n'ai trouvé aucune relation de Möbius simple (c, −c, ±1/c) entre S(E) et S(Eᵀ) sur trois classes fertiles (`transp.py`).
* J'ai lancé `s3` sur les 5 rotations du miroir jusqu'à **40 000** : rien, 52 millions de candidats par rotation (`mirror_40000.txt`). Il faut soit pousser le miroir jusqu'à 100 000, soit corriger le texte.

**« Forced fraction » (`exact_rotations.py`).** C'est le test c = ∞ pour chacune des 5 représentations. D'après `dna_iff`, conclure « ce représentant n'est l'ADN d'aucune coïncidence » est exact. Pour la classe, cela ne dit rien de plus.

## 4. Les conditions nécessaires appliquées aux 1 141 classes : PAS DE FAILLE

J'ai revérifié indépendamment les 1 141 exclusions (`sterile_check.py`, `ideal_check.py`, `ideal_hnf.py`, `ideal_red.py`).

* **1 095 classes « t négatif ».** det M a été calculé exactement dans Q[u]/(u² − tu + 1) : la partie en u est nulle et la valeur est < 0. Les 1 095 sont confirmées. C'est l'hypothèse de `sterile_norm` avec u = e^{iθ}.
* **8 classes « zéro mod l en t ».** Dans F_l[u]/(u² − tu + 1) : t² − 4 n'est pas un carré, det M = 0 et M ≠ 0. Les 8 sont confirmées. Le Frobenius est bien le miroir et δ ≠ 0.
* **22 variantes en q = u².** Elles ne sont pas en Lean. J'ai vérifié l'argument sur papier :
  * M est pur en parité (vérifié), x est de parité homogène, et l'égalité des idéaux passe à Z[q^±] en prenant les parties paires ;
  * il faut q₀ ≠ 1 et un σ avec σ(q₀) = q₀⁻¹, ce que donne Frob^d pour un polynôme auto-réciproque irréductible de degré 2d ;
  * l'argument reste valable pour l = 2.

  J'ai aussi vérifié numériquement l'irréductibilité, l'auto-réciprocité, P(1) ≠ 0, det = 0 et M ≠ 0 : les 22 sont confirmées.
* **16 classes « idéal ».** Je teste toutes les moitiés x (y compris les répartitions f^i f̄^{e−i}), dans les deux parités. Les deux parités sont réalisées par la même classe, puisque (g₁,g₂) → (T⁻¹g₁, T⁻¹g₂) change x en u·x ; ne décaler que par des puissances paires, comme le fait `ideal2.py`, suffit donc. Résultat : les 16 sont réfutées.
  * **9 classes** ont un certificat ponctuel explicite : un point de F_{l^k} où (x̄,y,x) s'annule et M ne s'annule pas.
  * **7 classes** — m = 18 (×2), 22, 30 (×2), 34 (×2) — ont toutes leurs entrées de M divisibles par u⁴ + 1. Une fois ce facteur retiré, l'indice de l'idéal des entrées vaut 1, contre 81 (ou 625) pour celui de la moitié. Il n'existe aucun certificat ponctuel : la moitié ne rencontre son miroir hors du centre qu'aux racines de u⁴ + 1 (mod 3 ou mod 5), où M s'annule aussi (`phi8.py`).

  → La phrase du §9 de THEOREM, « the classes excluded by the ideals all have a point … the mirror forces M to vanish, which it does not », est **fausse pour ces 7 classes** (le README dit plus justement « les 9 classes où le test s'applique »). L'heuristique « si stériles, la raison est au centre » perd donc une partie de son appui : 7 stériles connues ont une obstruction non ponctuelle, de type indice ou non réduit. Je n'ai trouvé aucun faux négatif.
* **Jumelles.** Elles passent bien les deux conditions. det M = f·f̄ avec deg f = 26, le pgcd des entrées vaut 1, et l'égalité des HNF tient pour les deux moitiés et les deux parités (indice 4 des deux côtés).

## 5. La « stabilité » des jumelles est-elle un artefact ? FAILLE POSSIBLE, résiduelle

* **Fertiles, meilleure rotation** (`minsol.py`, `s3` ≤ 600) : le premier sol est ≤ 6,7·m pour les 166 classes. Le maximum est 101 pour (1,1,1,9,7), m = 15 ; tous les maxima sont ≤ 161.
* **Fertiles, rotation par rotation, c'est très dispersé** (`tailA/B.out`). Une seule rotation peut exiger N = 6 595 (≈ 275·m) : c'est la rotation 3 de (1,1,2,3,4,1,5), m = 24, alors que la meilleure rotation donne 116. Les 12 rotations « lentes » testées ont toutes un sol ≤ 6 595.
* **Les jumelles**, elles, sont au-delà de 100 000 sur les 5 rotations (≈ 3 600·m), au-delà de 40 000 pour le miroir, et sans rien hors fenêtre pour N ≤ 400. Ce sont des valeurs aberrantes d'environ trois ordres de grandeur. Leurs matrices E (~800) ont pourtant la même taille que celles des fertiles du même m.
* **Mais** l'ensemble des sols est infini (orbites de E², familles de germination) et aucune borne de hauteur n'est prouvée. Un sol de hauteur > 10⁵ n'est donc pas exclu. Je ne vois ni artefact de convention (rotations, signes, fenêtre à la limite), ni de calcul.

## Où c'est solide, où ça peut céder

* **Solide** : l'équivalence ADN ⇔ sol (Lean), le passage aux classes, le recensement des 1 309 classes, l'identification des 166 fertiles, les 1 141 exclusions (refaites indépendamment, y compris les 38 qui ne sont pas en Lean), la correction et la sensibilité de `s3`.
* **Peut céder** :
  * (i) le miroir (1,2,2,11,9) n'est couvert que jusqu'à 40 000 (par moi), pas jusqu'à 100 000 ;
  * (ii) la borne « 100 000 » est une borne en fenêtre, pas en hauteur absolue ;
  * (iii) la phrase du §9 sur les 16 classes exclues par les idéaux est inexacte pour 7 d'entre elles, ce qui affaiblit l'argument « au centre » ;
  * (iv) sans borne de hauteur démontrée, OUVERT reste ouvert.
