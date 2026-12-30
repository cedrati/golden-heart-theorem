<p align="center"><b><a href="THEOREM.fr.md">Le théorème</a></b> (<a href="THEOREM.fr.pdf">PDF</a>) · <b><a href="lean/README.md">Lean</a></b> · <b><a href="PRIOR-WORK.md">Travaux antérieurs</a></b> · <b><a href="research/README.md">Notes</a></b> · <b><a href="README.md">English</a></b></p>

# Le théorème du cœur d'or

*Translations fractionnaires quantiques, et coïncidences entre polynômes de Jones et fractions quantiques.*
Olivier Cedrati et Claude (Anthropic), décembre 2026.

```math
J(A)=u^{-1}\,\Sigma(B)
```

**En une phrase.** Un nœud rationnel a un polynôme (Jones), une fraction en a un autre (son dénominateur quantique). Un seul théorème, vérifié par Lean, construit des familles infinies où les deux sont le même, et le nombre d'or en est le cas le plus simple. Un second théorème dit que c'est général : **toute** coïncidence de ce genre est le début d'une famille infinie.

<p align="center"><img src="figures/heart_fr.svg" alt="Un cœur au centre contient le motif central : x+2, 1, x pour le nœud et x, x+4 pour la fraction. Le bord gauche est 2, 1 et le bord droit est 3, sur les deux lignes. En dessous, un exemple : le polynôme de Jones du nœud 89/(-32) et le dénominateur quantique de 35/89 ont les mêmes coefficients." width="860"></p>

| | |
| --- | --- |
| **Le théorème** | [Énoncé et preuve](THEOREM.fr.md), [**vérifié par Lean**](lean/README.md) |
| **Le cas doré** | Pour $p=1$, le théorème donne **toutes** les coïncidences dorées, et Lean le vérifie |
| **L'objet clé** | Une matrice $\Lambda$ qui agit comme un pas de $(p-2)/p$, là où le groupe n'a que des pas entiers |
| **Relectures** | Par des IA seulement. **Aucun humain ne l'a encore relu** |
| **Nouveauté** | Le critère du §4 ci-dessous est proche de résultats connus (Kanenobu, 1989). Nous n'avons pas trouvé le théorème principal dans une [recherche limitée](PRIOR-WORK.md). Cela ne prouve pas qu'il est nouveau |
| **Pas vérifié par Lean** | Que notre expression matricielle est le polynôme de Jones : c'est un théorème de Lawrence et Rosenstein, que nous citons |

## 1. Le cœur

On écrit un nœud et une fraction en fractions continues. Dans beaucoup de coïncidences, le même **cœur** apparaît, avec un nombre libre $x$ :

- côté nœud : $[\ldots,\ x+p-1,\ 1,\ x,\ \ldots]$
- côté fraction : $[\ldots,\ x,\ x+p+1,\ \ldots]$

Autour de lui, il y a deux **bords**, les mêmes des deux côtés. Le cœur ne change jamais. La question est : **quels bords sont permis ?** Le théorème donne une réponse infinie : une paire de bords marche dès qu'une matrice $\Lambda$ envoie l'un sur l'autre.

**Exemple, $p=3$, $x=1$.** $[2,1,\mathbf{3,1,1},3]=89/32$ et $[2,1,\mathbf{1,5},3]=89/35$. Les coefficients sont $1,3,6,9,12,14,14,12,9,5,3,1$ des deux côtés.

## 2. Pourquoi : un pas que le groupe ne possède pas

<p align="center"><img src="figures/shift_fr.svg" alt="En haut : la matrice T avance par pas entiers, de 0 à 1 puis 2. En bas : la matrice Lambda, pour p = 3, envoie 1/3 sur 2/3 et 4/3 sur 5/3." width="860"></p>

Le groupe modulaire déplace la droite par pas entiers, $z\mapsto z+1$. La matrice $\Lambda$ est une version quantique de $z\mapsto z+\frac{p-2}{p}$, qui n'est pas dans le groupe quand $p\ge3$. Elle ne respecte pas tout le groupe, seulement une partie : elle transporte un sous-groupe sur un autre. Chaque élément de ce sous-groupe donne alors une coïncidence.

## 3. Comment se construisent les bons bords

<p align="center"><img src="figures/flanks_fr.svg" alt="Un arbre pour p = 3. Il part de 1/0 et n'utilise que des multiples de 3 : 3/1, 6/1, 9/1, puis 8/3 = 3 - 1/3 et 10/3 = 3 + 1/3. Les numérateurs des bords sont 3, 9, 18, 27, 24, 30. La fraction 5/3 est interdite." width="860"></p>

Les deux bords ont le même numérateur $pM$. Le dénominateur vaut $M+e$ à droite. À gauche, lu dans l'autre sens, il vaut $pM-(M-e)$ : le même nombre $e$, avec le signe opposé. Les bords sont permis quand $M/e$ se construit **uniquement avec des multiples de $p$**, en fraction continue signée. Nous avons d'abord trouvé cette règle dans une table d'exemples ; c'est la même condition que celle donnée par $\Lambda$ ([détails et statut](THEOREM.fr.md#5-la-règle-sur-les-fractions-continues)).

## 4. La place du nombre d'or

<p align="center"><img src="figures/map_fr.svg" alt="Trois cases. p = 1 : pas entier, nœud trivial, le nombre d'or. p = 2 : pas nul, entrelacs de Hopf. p au moins 3 : pas fractionnaire, entrelacs torique T(2,p), familles F1 à F9 et au-delà." width="860"></p>

Pour $p=1$, le pas vaut $-1$, un nombre entier, et $\Lambda$ est simplement la matrice $T^{-1}$. Le théorème donne alors le [théorème doré](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.fr.md) : les coïncidences où $a^2+a\equiv1 \pmod s$, l'équation du nombre d'or. **Il les donne toutes.**

**Quand une telle matrice existe-t-elle ?** Pour deux fractions $c$ et $c'$ de même dénominateur, une matrice comme $\Lambda$ existe exactement quand $J\bar J$ est le même pour les deux nœuds, où $\bar J$ est le polynôme de l'image miroir. Les jumeaux de Jones, comme la [paire 943](https://github.com/cedrati/jones-rational-coincidences), vérifient cette condition : leur matrice agit comme un pas de $23/943=1/41$.

## 5. Ce qui est prouvé, et ce qui ne l'est pas

| Énoncé | Statut |
| --- | --- |
| Le théorème du cœur, pour tout entier $p$ et toute paire de bords construite depuis les deux points de départ | **Vérifié par Lean** |
| Le reste est le polynôme de Jones de l'entrelacs torique $T(2,p)$, à une unité et au miroir près | La formule est **vérifiée par Lean** ; y lire un entrelacs torique est classique |
| $p=1$ donne toutes les coïncidences dorées | **Vérifié par Lean** |
| Une matrice comme $\Lambda$ existe si et seulement si $J\bar J$ est le même | **Vérifié par Lean** |
| Si le polynôme de Jones de $s/(-a)$ est le dénominateur quantique de $b/s$, à une unité près, alors $a+a^\ast\equiv b-b^\ast \pmod s$ | **Vérifié par Lean** |
| La règle des multiples de $p$ | Équivalence des deux groupes **prouvée** sur papier ; lecture des bords **calculée**, aucune exception sur 27 737 paires |
| **Toute** coïncidence entre un nœud et une fraction, de dénominateur supérieur à 2, est le début d'une famille infinie, portée par une matrice qui agit comme une translation rationnelle | **Vérifié par Lean**, pour tous les dénominateurs ([preuve](THEOREM.fr.md#8-toute-coïncidence-est-le-début-dune-famille-infinie)). C'était notre conjecture |
| Il n'y a pas d'autres bords pour ce cœur | **Conjecturé** ; calculé jusqu'au dénominateur 3 000 |
| Coïncidences avec $s$ sous 30 000 et $a-b=p$ entre 3 et 9 : il y en a 741. Le théorème en donne 516, qui sont toutes celles à reste torique. Un second cœur, avec la même $\Lambda$, en donne 71 de plus | **Calculé** ; les deux constructions sont **vérifiées par Lean**. Les 154 autres viennent de six autres cœurs du même genre, dont les familles sont aussi **vérifiées par Lean** : **aucune ne reste sans explication** dans ce domaine |
| En dessous de 3 000 : les 518 classes à reste torique sont toutes expliquées ; les 249 autres relèvent toutes d'un autre cœur, avec sa propre famille infinie | **Calculé** ; la famille infinie de chacune est **vérifiée par Lean** |
| Le recensement des classes qui donnent les premières coïncidences, pour $a-b$ de 1 à 34 : 1 309 classes, 1 307 tranchées (166 fertiles, 1 141 stériles) | Chaque coïncidence **calculée** exactement ; les certificats de stérilité **vérifiés par Lean** ([§9](THEOREM.fr.md)) |
| **Parité** : si la somme du mot d'une classe est paire, la classe ne donne aucune coïncidence (571 classes d'un coup) | **Vérifié par Lean** (`E2Bridge.lean`, `d2_odd`) |
| Nos vecteurs quantiques sont les $q$-rationnels de Morier-Genoud et Ovsienko, et la matrice $E$ agit comme le miroir $u\leftrightarrow u^{-1}$ | **Vérifié par Lean** (`QRational.lean`, `Mirror.lean`) |
| Les deux classes ouvertes $(1,9,11,2,2)$ et $(1,2,2,11,9)$ : aucune coïncidence de déterminant jusqu'à $10^{11}$ (516 767 887 candidats chacune) | **Calculé** ; la complétude de la recherche est une preuve écrite. **Ouvert** au-delà |

## 6. Pour aller plus loin

- [**THEOREM.fr.md**](THEOREM.fr.md) : l'énoncé, la preuve, le cas doré, le critère, les questions ouvertes, et une [synthèse](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit).
- [**lean/**](lean/README.md) : les fichiers Lean, ce qu'ils disent et ce qu'ils ne disent pas (en anglais). Commencer par [`Statements.lean`](lean/Statements.lean), qui réécrit les définitions et les énoncés principaux pour la relecture.
- [**PRIOR-WORK.md**](PRIOR-WORK.md) : ce qui était déjà connu, et qui lire (en anglais).
- [**research/**](research/README.md) : les notes de travail et les programmes, avec les résultats négatifs.
- [**jones-rational-coincidences**](https://github.com/cedrati/jones-rational-coincidences) : le point de départ, avec la paire 943.

**Comment il a été trouvé.** Olivier Cedrati a dirigé le travail et a rappelé le motif du cœur au moment où la recherche partait vers de plus gros calculs. Claude a fait les calculs, les preuves et les fichiers Lean. ChatGPT a relu les résultats et soulevé des objections ; plusieurs ont changé le travail.

**Une erreur ?** Ouvrez une « issue », en français ou en anglais. **Contact :** [olivier@cedrati.fr](mailto:olivier@cedrati.fr)

**Licence :** [Apache 2.0](LICENSE) pour le code, [CC BY 4.0](LICENSE-TEXT.md) pour le texte et les figures.
