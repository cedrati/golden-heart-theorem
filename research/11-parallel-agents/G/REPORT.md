# Piste G : où sont les sols ? La bande de Farey de l'axe de E

Agent G, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier et importent `../C`, `../O`.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. L'objet : la bande de Farey de l'axe de E

On prend la géodésique qui joint les deux points fixes ξ₋ et ξ₊ de E, et les triangles de Farey qu'elle traverse. Leurs sommets forment la **bande** de E. Ce sont les réduites et réduites intermédiaires [w₁; …, w_{i−1}, j], avec 1 ≤ j ≤ w_i, du développement périodique ξ₊ = [w̄].

E préserve la bande (**démontré**, immédiat : E préserve l'axe et le pavage de Farey). Modulo E, la bande est **finie** : elle compte Σwᵢ + 2 sommets par période, soit 21 pour le cousin et 27 pour les jumelles (**calculé**, `strip.py` ; la marche dans les triangles utilise des comparaisons exactes avec √disc).

Les sols forment un ensemble stable par E (miroir de C/Lean). On peut donc tester **exactement** tous les sommets de la bande.

## 1. Le cousin (2,2,5,5,5) et quatre autres classes (tâche 1)

**Cousin (calculé, `soils.py`, hauteur ≤ 400).**
- Les sols trouvés sont 5/2, −5/26 = E^{±1}·5/2 et 285/86.
- Le sol 5/2 = [2;2] a pour partenaire c′ = 140/57 = [2;2,5,5] = E·0.
  - c est le préfixe de longueur 2 du mot, c′ son préfixe de longueur 4.
  - Les deux sont des sommets de la bande.
- Le sol 285/86 = [3;3,5,2,2] a pour partenaire [2;2,5,3,3,5,5].
  - Il n'est pas dans l'orbite de 5/2 sous ⟨E, P_{5/2}⟩ (`cousin_orbits.txt`).
  - Il y a donc au moins 2 orbites de sols.

**Famille parabolique explicite (calculé, k = 1, 2, …).** On pose C = (2,2,5,5) (le mot privé de sa dernière lettre) et A = (2,2). L'orbite de 5/2 sous P_{5/2} contient :

  **c_k = [A, k, C̃] = [2;2,k,5,5,2,2]** et **c′_k = [C, k, C] = [2;2,5,5,k,2,2,5,5]**, où C̃ est le retourné de C.

Exemples : k = 1 donne 1115/474 → 31360/12769, et k = 2 donne 1815/754 → 50960/20749. Pour k = ∞, on retrouve 5/2 → 140/57.

Les fractions continues des sols contiennent donc bien des blocs de w et de son retourné. Mais c′ ne s'obtient pas de c par une opération fixe : c′ = [C, k, C], alors que c = [A, k, C̃] (**conjecture** pour tout k ; vérifié sur 8 termes).

**Petites classes (calculé, hauteur ≤ 150).** (3,3,3), (1,1,2,3,2), (1,2,2,1,5), (1,3,3), (1,1,4,1,6), (1,1,7) et (9) ont de 18 à 541 sols. Le premier sol est toujours un sommet de la bande. Par exemple, pour (1,2,2,1,5) : 7/5 = [1;2,2] → 57/40 = [1;2,2,1,5] = E·∞.

## 2. La règle conjecturale et le recensement (tâche 2)

**Règle B.** « Le premier sol est l'unique sommet admissible de la bande, et son partenaire c′ est aussi dans la bande. »

**Recensement des 166 classes fertiles (calculé, `census.py`, `census_rot.py`, `allclasses.txt`).**

| Situation | Classes fertiles |
| --- | --- |
| Un sol dans la bande, avec c et c′ tous deux dans la bande | 124 / 166 |
| Sommets admissibles présents, mais aucun n'est un sol | 24 |
| Aucun sommet admissible dans la bande | 18 |

- Le nombre de sommets admissibles ne dépend pas de la rotation du mot (testé sur toutes les rotations).
- **Couche 1** (cusps voisins d'un sommet, x = x₀ + k·v, |k| ≤ 3000) : elle donne un sol pour 20 des 42 classes restantes. Les 22 autres n'ont aucun sol à distance ≤ 1 de la bande (`layer1_census.txt`).
- Distances de Farey (c, c′) du meilleur sol de hauteur ≤ 200 (`soil_dist.tsv`) :

| (c, c′) | (0,0) | (1,1) | (1,2) ou (2,1) | (2,2) | rien trouvé |
| --- | --- | --- | --- | --- | --- |
| Classes | 123 | 15 | 9 | 16 | 3 |

**Positions dans la bande.** Écrits comme réduites intermédiaires (i, j) de ξ₊ modulo E (`strip_soil_labels.tsv`), les sols de la bande occupent surtout les positions (i ≡ 1, j = w_i ; c′ ≡ 0) et (2, j < w ; 4). Il n'y a pas de règle unique (`ic.txt`). **Négatif** : aucune formule « palindrome construit sur w » ne couvre toutes les classes.

**Ce que la règle prédit pour les jumelles (calculé, exact, `twins_strip.txt`).** Pour les 5 rotations de (1,9,11,2,2) et les 5 de son miroir (1,2,2,11,9), **la bande ne contient aucun sommet admissible** (0 sur 27 par période). La règle B ne propose donc aucun candidat : il n'y a pas de D_c à calculer.

Couche 1 des jumelles et du miroir, |k| ≤ 10 000 : 9 183 et 9 796 points admissibles, **aucun zéro de d₂** (`layer1_twins_K10000.txt`). Une passe à |k| ≤ 100 000 a été lancée puis arrêtée faute de temps.

**Mais ce n'est pas une obstruction.** 18 classes fertiles ont aussi une bande sans sommet admissible, comme (1,6,1,6,7), (3,3,3,5,5) ou (1,1,1,2,1,2,1,2,6) avec m = 28. Leurs sols sont à distance 1 ou 2 de la bande.

**Statistique seulement (calculé, sur les 1 309 classes).**

| Classes | Bande sans sommet admissible |
| --- | --- |
| Fertiles | 18 / 166 (11 %) |
| Stériles | 673 / 1 141 (59 %) |
| Ouvertes (les 2) | 2 / 2 |

## 3. Le mot des jumelles et celui du cousin (tâche 3)

| | (2,2,5,5,5) | (1,9,11,2,2) |
| --- | --- | --- |
| Égal à son retourné à rotation près | oui | **non** (le miroir est une autre classe) |
| Produit de deux palindromes | oui, (2,2)·(5,5,5) | **non** |
| Σwᵢ | 19 | 25 |

- **Démontré** : les matrices (c,1;1,0) sont symétriques. Donc retourner le mot transpose le produit, et « réversible » signifie « E conjugué à Eᵀ dans GL₂(ℤ) », c'est-à-dire une classe de forme ambiguë. Les jumelles ne sont pas ambiguës : leur classe et celle du miroir sont inverses l'une de l'autre (cohérent avec la classe [−560, 590, 119] de T).
- **Calculé** : la réversibilité ne sépare rien. 100 classes fertiles ne sont pas réversibles. Parmi les classes à la fois non réversibles et sans sommet admissible, on trouve 14 fertiles, 657 stériles et les 2 ouvertes.
- Les jumelles diffèrent du cousin par la bande (0 sommet admissible contre 1, qui est un sol). Elles en diffèrent aussi par la réversibilité, mais ce critère seul ne tranche pas.

## Résumé (10 lignes)

1. (Démontré) La bande de Farey de l'axe de E est stable par E et finie modulo E, avec Σwᵢ + 2 sommets par période. Tester tous ses sommets est donc un calcul fini.
2. (Calculé) Cousin : le sol 5/2 = [2;2] a pour partenaire E·0 = [2;2,5,5]. Ce sont des préfixes de w, tous deux dans la bande.
3. (Calculé, conjecture pour tout k) Famille parabolique du cousin : c_k = [2;2,k,5,5,2,2] et c′_k = [C,k,C] avec C = (2,2,5,5). Il y a une seconde orbite, 285/86 = [3;3,5,2,2].
4. (Calculé) Dans 124 des 166 classes fertiles, il existe un sol avec c et c′ tous deux sommets de la bande. C'est la règle B.
5. (Calculé) Il n'existe pas de formule palindromique unique en w : les positions des sols dans la bande varient selon les classes.
6. (Calculé, exact) Jumelles et miroir, pour les 10 rotations : **aucun sommet de la bande n'est admissible**. La règle B ne prédit aucun candidat.
7. (Calculé) Couche 1 des jumelles (|k| ≤ 10⁴, environ 19 000 points admissibles) : aucun zéro de d₂.
8. (Négatif, calculé) 18 classes fertiles ont aussi une bande sans sommet admissible. Ce n'est pas une obstruction, seulement un indice : cela touche 11 % des classes fertiles et 59 % des stériles.
9. (Démontré et calculé) Les jumelles ne sont pas réversibles (classe non ambiguë), le cousin l'est. Mais 100 classes fertiles ne sont pas réversibles : cela ne tranche rien.
10. (Conjecture) Il faut caractériser les 18 classes fertiles « hors bande » : leurs sols sont à distance de Farey 1 ou 2 de la bande. Une borne de distance, ou une règle de couche 2, donnerait un test fini pour les jumelles.
