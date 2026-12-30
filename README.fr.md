<p align="center"><b><a href="THEOREM.fr.md">Le théorème</a></b> (<a href="THEOREM.fr.pdf">PDF</a>) · <b><a href="lean/README.md">Lean</a></b> · <b><a href="PRIOR-WORK.md">Travaux antérieurs</a></b> · <b><a href="research/README.md">Notes</a></b> · <b><a href="README.md">English</a></b></p>

# Le théorème du cœur d'or

*Translations fractionnaires quantiques, et coïncidences entre polynômes de Jones et fractions quantiques.*
Olivier Cedrati et Claude (Anthropic), décembre 2026.

<p align="center"><img src="figures/formulas/9a3d152f23.svg" width="164" alt="J(A)=u^{-1}\,\Sigma(B)"></p>

**En une phrase.** Un nœud rationnel a un polynôme (Jones), une fraction en a un autre (son dénominateur quantique). Un seul théorème, vérifié par Lean, construit des familles infinies où les deux sont le même, et le nombre d'or en est le cas le plus simple. Un second théorème dit que c'est général : **toute** coïncidence de ce genre est le début d'une famille infinie.

<p align="center"><img src="figures/heart_fr.svg" alt="Un cœur au centre contient le motif central : x+2, 1, x pour le nœud et x, x+4 pour la fraction. Le bord gauche est 2, 1 et le bord droit est 3, sur les deux lignes. En dessous, un exemple : le polynôme de Jones du nœud 89/(-32) et le dénominateur quantique de 35/89 ont les mêmes coefficients." width="860"></p>

| | |
| --- | --- |
| **Le théorème** | [Énoncé et preuve](THEOREM.fr.md), [**vérifié par Lean**](lean/README.md) |
| **Le cas doré** | Pour <i>p</i> = 1, le théorème donne **toutes** les coïncidences dorées, et Lean le vérifie |
| **L'objet clé** | Une matrice Λ qui agit comme un pas de (<i>p</i> − 2)/<i>p</i>, là où le groupe n'a que des pas entiers |
| **Relectures** | Par des IA seulement. **Aucun humain ne l'a encore relu** |
| **Nouveauté** | Le critère du §4 ci-dessous est proche de résultats connus (Kanenobu, 1989). Nous n'avons pas trouvé le théorème principal dans une [recherche limitée](PRIOR-WORK.md). Cela ne prouve pas qu'il est nouveau |
| **Pas vérifié par Lean** | Que notre expression matricielle est le polynôme de Jones : c'est un théorème de Lawrence et Rosenstein, que nous citons |

## 1. Le cœur

On écrit un nœud et une fraction en fractions continues. Dans beaucoup de coïncidences, le même **cœur** apparaît, avec un nombre libre <i>x</i> :

- côté nœud : […, <i>x</i> + <i>p</i> − 1, 1, <i>x</i>, …]
- côté fraction : […, <i>x</i>, <i>x</i> + <i>p</i> + 1, …]

Autour de lui, il y a deux **bords**, les mêmes des deux côtés. Le cœur ne change jamais. La question est : **quels bords sont permis ?** Le théorème donne une réponse infinie : une paire de bords marche dès qu'une matrice Λ envoie l'un sur l'autre.

**Exemple, <i>p</i> = 3, <i>x</i> = 1.** [2,1,<b>3,1,1</b>,3] = 89/32 et [2,1,<b>1,5</b>,3] = 89/35. Les coefficients sont 1,3,6,9,12,14,14,12,9,5,3,1 des deux côtés.

## 2. Pourquoi : un pas que le groupe ne possède pas

<p align="center"><img src="figures/shift_fr.svg" alt="En haut : la matrice T avance par pas entiers, de 0 à 1 puis 2. En bas : la matrice Lambda, pour p = 3, envoie 1/3 sur 2/3 et 4/3 sur 5/3." width="860"></p>

Le groupe modulaire déplace la droite par pas entiers, <i>z</i> ↦ <i>z</i> + 1. La matrice Λ est une version quantique de <i>z</i> ↦ <i>z</i> + (<i>p</i> − 2)/<i>p</i>, qui n'est pas dans le groupe quand <i>p</i> ≥ 3. Elle ne respecte pas tout le groupe, seulement une partie : elle transporte un sous-groupe sur un autre. Chaque élément de ce sous-groupe donne alors une coïncidence.

## 3. Comment se construisent les bons bords

<p align="center"><img src="figures/flanks_fr.svg" alt="Un arbre pour p = 3. Il part de 1/0 et n'utilise que des multiples de 3 : 3/1, 6/1, 9/1, puis 8/3 = 3 - 1/3 et 10/3 = 3 + 1/3. Les numérateurs des bords sont 3, 9, 18, 27, 24, 30. La fraction 5/3 est interdite." width="860"></p>

Les deux bords ont le même numérateur <i>pM</i>. Le dénominateur vaut <i>M</i> + <i>e</i> à droite. À gauche, lu dans l'autre sens, il vaut <i>pM</i> − (<i>M</i> − <i>e</i>) : le même nombre <i>e</i>, avec le signe opposé. Les bords sont permis quand <i>M</i>/<i>e</i> se construit **uniquement avec des multiples de <i>p</i>**, en fraction continue signée. Nous avons d'abord trouvé cette règle dans une table d'exemples ; c'est la même condition que celle donnée par Λ ([détails et statut](THEOREM.fr.md#5-la-règle-sur-les-fractions-continues)).

## 4. La place du nombre d'or

<p align="center"><img src="figures/map_fr.svg" alt="Trois cases. p = 1 : pas entier, nœud trivial, le nombre d'or. p = 2 : pas nul, entrelacs de Hopf. p au moins 3 : pas fractionnaire, entrelacs torique T(2,p), familles F1 à F9 et au-delà." width="860"></p>

Pour <i>p</i> = 1, le pas vaut −1, un nombre entier, et Λ est simplement la matrice <i>T</i><sup>−1</sup>. Le théorème donne alors le [théorème doré](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.fr.md) : les coïncidences où <i>a</i><sup>2</sup> + <i>a</i> ≡ 1 (mod <i>s</i>), l'équation du nombre d'or. **Il les donne toutes.**

**Quand une telle matrice existe-t-elle ?** Pour deux fractions <i>c</i> et <i>c</i>′ de même dénominateur, une matrice comme Λ existe exactement quand <i>JJ̄</i> est le même pour les deux nœuds, où <i>J̄</i> est le polynôme de l'image miroir. Les jumeaux de Jones, comme la [paire 943](https://github.com/cedrati/jones-rational-coincidences), vérifient cette condition : leur matrice agit comme un pas de 23/943 = 1/41.

## 5. Ce qui est prouvé, et ce qui ne l'est pas

| Énoncé | Statut |
| --- | --- |
| Le théorème du cœur, pour tout entier <i>p</i> et toute paire de bords construite depuis les deux points de départ | **Vérifié par Lean** |
| Le reste est le polynôme de Jones de l'entrelacs torique <i>T</i>(2,<i>p</i>), à une unité et au miroir près | La formule est **vérifiée par Lean** ; y lire un entrelacs torique est classique |
| <i>p</i> = 1 donne toutes les coïncidences dorées | **Vérifié par Lean** |
| Une matrice comme Λ existe si et seulement si <i>JJ̄</i> est le même | **Vérifié par Lean** |
| Si le polynôme de Jones de <i>s</i>/(−<i>a</i>) est le dénominateur quantique de <i>b</i>/<i>s</i>, à une unité près, alors <i>a</i> + <i>a</i><sup>∗</sup> ≡ <i>b</i> − <i>b</i><sup>∗</sup> (mod <i>s</i>) | **Vérifié par Lean** |
| La règle des multiples de <i>p</i> | Équivalence des deux groupes **prouvée** sur papier ; lecture des bords **calculée**, aucune exception sur 27 737 paires |
| **Toute** coïncidence entre un nœud et une fraction, de dénominateur supérieur à 2, est le début d'une famille infinie, portée par une matrice qui agit comme une translation rationnelle | **Vérifié par Lean**, pour tous les dénominateurs ([preuve](THEOREM.fr.md#8-toute-coïncidence-est-le-début-dune-famille-infinie)). C'était notre conjecture |
| Il n'y a pas d'autres bords pour ce cœur | **Conjecturé** ; calculé jusqu'au dénominateur 3 000 |
| Coïncidences avec <i>s</i> sous 30 000 et <i>a</i> − <i>b</i> = <i>p</i> entre 3 et 9 : il y en a 741. Le théorème en donne 516, qui sont toutes celles à reste torique. Un second cœur, avec la même Λ, en donne 71 de plus | **Calculé** ; les deux constructions sont **vérifiées par Lean**. Les 154 autres viennent de six autres cœurs du même genre, dont les familles sont aussi **vérifiées par Lean** : **aucune ne reste sans explication** dans ce domaine |
| En dessous de 3 000 : les 518 classes à reste torique sont toutes expliquées ; les 249 autres relèvent toutes d'un autre cœur, avec sa propre famille infinie | **Calculé** ; la famille infinie de chacune est **vérifiée par Lean** |
| Le recensement des classes qui donnent les premières coïncidences, pour <i>a</i> − <i>b</i> de 1 à 34 : 1 309 classes, 1 307 tranchées (166 fertiles, 1 141 stériles) | Chaque coïncidence **calculée** exactement ; les certificats de stérilité **vérifiés par Lean** ([§9](THEOREM.fr.md)) |
| **Parité** : si la somme du mot d'une classe est paire, la classe ne donne aucune coïncidence (571 classes d'un coup) | **Vérifié par Lean** (`E2Bridge.lean`, `d2_odd`) |
| Nos vecteurs quantiques sont les <i>q</i>-rationnels de Morier-Genoud et Ovsienko, et la matrice <i>E</i> agit comme le miroir <i>u</i> ↔ <i>u</i><sup>−1</sup> | **Vérifié par Lean** (`QRational.lean`, `Mirror.lean`) |
| Les deux classes ouvertes (1,9,11,2,2) et (1,2,2,11,9) : aucune coïncidence de déterminant jusqu'à 10<sup>11</sup> (516 767 887 candidats chacune) | **Calculé** ; la complétude de la recherche est une preuve écrite. **Ouvert** au-delà |

## 6. La question ouverte : les jumelles

**D'où elle vient.** Chaque coïncidence a un « ADN » : une matrice entière <i>h</i>, qu'on lit comme un mot de nombres positifs, par exemple (1,9,11,2,2). Il ne dépend que de l'écart <i>m</i> = <i>a</i> − <i>b</i> entre les deux nœuds et la fraction. Pour chaque <i>m</i>, il y a un nombre fini de classes d'ADN. Une classe est **fertile** si elle donne des coïncidences, et alors une infinité d'après le §8 du théorème ; elle est **stérile** si elle n'en donne aucune.

**Le recensement.** Pour <i>m</i> de 1 à 34, il y a 1 309 classes. 166 sont fertiles, chacune avec un exemple exact (**calculé**). 1 141 sont stériles, chacune avec un certificat (**vérifié par Lean**). **Il en reste deux**, toutes deux avec <i>m</i> = 28 : (1,9,11,2,2) et son image miroir (1,2,2,11,9). Nous les appelons **les jumelles**. Elles passent tous les tests que passent les classes fertiles, et pourtant on ne leur a jamais trouvé de coïncidence.

**Un seul nombre décide.** Pour chaque candidat <i>c</i> d'une classe, le calcul donne un entier <i>d</i><sub>2</sub>(<i>c</i>). Une coïncidence exige <i>d</i><sub>2</sub>(<i>c</i>) = 0. La question devient : **<i>d</i><sub>2</sub>(<i>c</i>) s'annule-t-il un jour pour les jumelles ?** Pour les 43 578 candidats de dénominateur jusqu'à 1 000, la réponse est non, et la plus petite valeur est ±1680 (**calculé**).

<p align="center"><img src="figures/twins_farey_fr.svg" alt="Le pavage de Farey entre -0,7 et 1,4, avec les fractions colorées selon la parité (impair/impair, impair/pair, pair/impair). Un grand arc doré, l'axe de E, va de -0,403 à 1,110. E modulo 2 garde les trois couleurs." width="860"></p>

**Ce qu'on sait, couche par couche.** 28 = 2<sup>2</sup>·7, et chaque facteur donne une loi.

| Couche | Ce qu'elle dit | Statut |
| --- | --- | --- |
| **2 : la parité** | On colore chaque fraction selon la parité de son numérateur et de son dénominateur. Si l'ADN échange deux couleurs, la classe est stérile : 571 classes d'un coup. Les jumelles gardent les trois couleurs, donc la parité ne dit rien sur elles | **Vérifié par Lean** |
| **7 : la loi modulo 7** | Pour les jumelles, <i>d</i><sub>2</sub> <i>n</i> ≡ 2 − 4<i>n</i><sup>2</sup> (mod 7), où <i>n</i> est le déterminant des nœuds. Un zéro n'est donc possible que si <i>n</i> ≡ ±2 (mod 7) | **Vérifié par Lean** |
| **Le miroir** | Les deux jumelles ont les mêmes valeurs de <i>d</i><sub>2</sub>, au signe près : elles sont fertiles ou stériles ensemble. À l'intérieur d'une jumelle, la matrice <i>E</i> change <i>d</i><sub>2</sub> en −<i>d</i><sub>2</sub> | Entre les jumelles : **preuve écrite**. Dans une jumelle : **vérifié par Lean** |
| **La recherche lointaine** | Aucune coïncidence pour <i>n</i> jusqu'à 10<sup>11</sup> : 516 767 887 candidats pour chaque jumelle | **Calculé** ; que la recherche n'oublie rien est une preuve écrite |
| **Les formes modulaires** | Le long des symétries qui conservent les candidats, <i>d</i><sub>2</sub> change d'une correction qui vient seulement d'une série d'Eisenstein, sans partie parabolique. La question se ramène à **une seule orbite** de candidats, celle de (−5,17), et à une seule équation. La correction est la même pour des classes fertiles : elle ne peut donc pas les distinguer | **Calculé** (Eisenstein) ; la réduction est une preuve écrite |
| **Les quasi-zéros** | Une suite infinie de candidats où <i>d</i><sub>2</sub> = ±1680, et deux familles infinies où <i>d</i><sub>2</sub> vaut au moins 1680 en valeur absolue : sur ces ensembles infinis, aucun zéro | **Vérifié par Lean** (`GapFamilies.lean`) |
| **Les tresses** | Notre représentation est la représentation de Burau du groupe des tresses à 3 brins, en <i>t</i> = −<i>u</i><sup>2</sup> ; <i>K</i><sub>0</sub> est un miroir. Rien, dans le langage des tresses, ne sépare les jumelles des classes fertiles | Burau : **vérifié par Lean** (`Burau.lean`) ; le reste : preuves écrites et calculs |

<p align="center"><img src="figures/twins_status_fr.svg" alt="Tableau de l'état des jumelles. Lean : si n n'est pas congru à plus ou moins 2 modulo 7, aucune coïncidence ; zéro double et miroir. Calculé : aucune coïncidence jusqu'à 10 puissance 11 ; |d2| au moins 1680 jusqu'au dénominateur 1000. Preuve écrite : pas d'autre symétrie. Ouvert : n congru à plus ou moins 2 modulo 7 et n au-delà de 10 puissance 11." width="860"></p>

**Ce qui reste.** Seuls les candidats avec <i>n</i> ≡ ±2 (mod 7) et <i>n</i> &gt; 10<sup>11</sup>. Les arguments locaux (modulo 2, modulo 7, les groupes de classes) ne peuvent pas conclure : ils donnent la même réponse pour les jumelles que pour certaines classes fertiles (**preuve écrite**). Si les jumelles sont stériles, la raison est donc globale. Dans les zéros connus, un zéro de <i>d</i><sub>2</sub> n'est jamais un accident : il vient toujours avec une vraie coïncidence et une symétrie de plus (**calculé** dans toutes les classes fertiles testées). C'est pourquoi nous pensons que les jumelles sont stériles, mais c'est une **conjecture**.

**La question, en une ligne.** Pour la classe (1,9,11,2,2), montrer que <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 pour tout <i>c</i> admissible, par exemple que |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680. C'est une question sur des sommes de type Dedekind ; les détails sont aux [§9 et §10 du théorème](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit) et dans les [notes des agents](research/11-parallel-agents/README.md). Toute idée est bienvenue dans une issue.

## 7. Les questions sur la question

Derrière les jumelles, il y a des questions d'un autre genre. Existe-t-il une raison globale cachée, invisible à tous les tests locaux ? Leur stérilité est-elle un fait rigide, ou un fait vrai par hasard ? Pourrait-elle même être indémontrable ? Les outils de la physique, où l'on retrouve le polynôme de Jones et les sommes de Farey, peuvent-ils aider ? Et une collaboration entre une personne et des IA peut-elle produire des résultats qui tiennent face à une relecture humaine ? Ce ne sont pas des résultats ; ces questions sont posées et expliquées sur [**une page à part**](QUESTIONS.fr.md).

## 8. Pour aller plus loin

- [**THEOREM.fr.md**](THEOREM.fr.md) : l'énoncé, la preuve, le cas doré, le critère, les questions ouvertes, et une [synthèse](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit).
- [**lean/**](lean/README.md) : les fichiers Lean, ce qu'ils disent et ce qu'ils ne disent pas (en anglais). Commencer par [`Statements.lean`](lean/Statements.lean), qui réécrit les définitions et les énoncés principaux pour la relecture.
- [**PRIOR-WORK.md**](PRIOR-WORK.md) : ce qui était déjà connu, et qui lire (en anglais).
- [**research/**](research/README.md) : les notes de travail et les programmes, avec les résultats négatifs.
- [**jones-rational-coincidences**](https://github.com/cedrati/jones-rational-coincidences) : le point de départ, avec la paire 943.

**Comment il a été trouvé.** Olivier Cedrati a dirigé le travail et a rappelé le motif du cœur au moment où la recherche partait vers de plus gros calculs. Claude a fait les calculs, les preuves et les fichiers Lean. ChatGPT a relu les résultats et soulevé des objections ; plusieurs ont changé le travail.

**Une erreur ?** Ouvrez une « issue », en français ou en anglais. **Contact :** [olivier@cedrati.fr](mailto:olivier@cedrati.fr)

**Licence :** [Apache 2.0](LICENSE) pour le code, [CC BY 4.0](LICENSE-TEXT.md) pour le texte et les figures.
