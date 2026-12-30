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

## 6. La question ouverte : les jumelles

**D'où elle vient.** Chaque coïncidence a un « ADN » : une matrice entière $h$, qu'on lit comme un mot de nombres positifs, par exemple $(1,9,11,2,2)$. Il ne dépend que de l'écart $m=a-b$ entre les deux nœuds et la fraction. Pour chaque $m$, il y a un nombre fini de classes d'ADN. Une classe est **fertile** si elle donne des coïncidences, et alors une infinité d'après le §8 du théorème ; elle est **stérile** si elle n'en donne aucune.

**Le recensement.** Pour $m$ de 1 à 34, il y a 1 309 classes. 166 sont fertiles, chacune avec un exemple exact (**calculé**). 1 141 sont stériles, chacune avec un certificat (**vérifié par Lean**). **Il en reste deux**, toutes deux avec $m=28$ : $(1,9,11,2,2)$ et son image miroir $(1,2,2,11,9)$. Nous les appelons **les jumelles**. Elles passent tous les tests que passent les classes fertiles, et pourtant on ne leur a jamais trouvé de coïncidence.

**Un seul nombre décide.** Pour chaque candidat $c$ d'une classe, le calcul donne un entier $d_2(c)$. Une coïncidence exige $d_2(c)=0$. La question devient : **$d_2(c)$ s'annule-t-il un jour pour les jumelles ?** Pour les 43 578 candidats de dénominateur jusqu'à 1 000, la réponse est non, et la plus petite valeur est $\pm1680$ (**calculé**).

<p align="center"><img src="figures/twins_farey_fr.svg" alt="Le pavage de Farey entre -0,7 et 1,4, avec les fractions colorées selon la parité (impair/impair, impair/pair, pair/impair). Un grand arc doré, l'axe de E, va de -0,403 à 1,110. E modulo 2 garde les trois couleurs." width="860"></p>

**Ce qu'on sait, couche par couche.** $28=2^2\cdot7$, et chaque facteur donne une loi.

| Couche | Ce qu'elle dit | Statut |
| --- | --- | --- |
| **2 : la parité** | On colore chaque fraction selon la parité de son numérateur et de son dénominateur. Si l'ADN échange deux couleurs, la classe est stérile : 571 classes d'un coup. Les jumelles gardent les trois couleurs, donc la parité ne dit rien sur elles | **Vérifié par Lean** |
| **7 : la loi modulo 7** | Pour les jumelles, $d_2\,n\equiv2-4n^2 \pmod 7$, où $n$ est le déterminant des nœuds. Un zéro n'est donc possible que si $n\equiv\pm2 \pmod 7$ | **Vérifié par Lean** |
| **Le miroir** | Les deux jumelles ont les mêmes valeurs de $d_2$, au signe près : elles sont fertiles ou stériles ensemble. À l'intérieur d'une jumelle, la matrice $E$ change $d_2$ en $-d_2$ | Entre les jumelles : **preuve écrite**. Dans une jumelle : **vérifié par Lean** |
| **La recherche lointaine** | Aucune coïncidence pour $n$ jusqu'à $10^{11}$ : 516 767 887 candidats pour chaque jumelle | **Calculé** ; que la recherche n'oublie rien est une preuve écrite |
| **Les formes modulaires** | Le long des symétries qui conservent les candidats, $d_2$ change d'une correction qui vient seulement d'une série d'Eisenstein, sans partie parabolique. La question se ramène à **une seule orbite** de candidats, celle de $(-5,17)$, et à une seule équation. La correction est la même pour des classes fertiles : elle ne peut donc pas les distinguer | **Calculé** (Eisenstein) ; la réduction est une preuve écrite |
| **Les quasi-zéros** | Une suite infinie de candidats où $d_2=\pm1680$, et deux familles infinies où $d_2$ vaut au moins 1680 en valeur absolue : sur ces ensembles infinis, aucun zéro | **Vérifié par Lean** (`GapFamilies.lean`) |
| **Les tresses** | Notre représentation est la représentation de Burau du groupe des tresses à 3 brins, en $t=-u^2$ ; $K_0$ est un miroir. Rien, dans le langage des tresses, ne sépare les jumelles des classes fertiles | Burau : **vérifié par Lean** (`Burau.lean`) ; le reste : preuves écrites et calculs |

<p align="center"><img src="figures/twins_status_fr.svg" alt="Tableau de l'état des jumelles. Lean : si n n'est pas congru à plus ou moins 2 modulo 7, aucune coïncidence ; zéro double et miroir. Calculé : aucune coïncidence jusqu'à 10 puissance 11 ; |d2| au moins 1680 jusqu'au dénominateur 1000. Preuve écrite : pas d'autre symétrie. Ouvert : n congru à plus ou moins 2 modulo 7 et n au-delà de 10 puissance 11." width="860"></p>

**Ce qui reste.** Seuls les candidats avec $n\equiv\pm2 \pmod 7$ et $n>10^{11}$. Les arguments locaux (modulo 2, modulo 7, les groupes de classes) ne peuvent pas conclure : ils donnent la même réponse pour les jumelles que pour certaines classes fertiles (**preuve écrite**). Si les jumelles sont stériles, la raison est donc globale. Dans les zéros connus, un zéro de $d_2$ n'est jamais un accident : il vient toujours avec une vraie coïncidence et une symétrie de plus (**calculé** dans toutes les classes fertiles testées). C'est pourquoi nous pensons que les jumelles sont stériles, mais c'est une **conjecture**.

**La question, en une ligne.** Pour la classe $(1,9,11,2,2)$, montrer que $d_2(c)\ne0$ pour tout $c$ admissible, par exemple que $|d_2(c)|\ge1680$. C'est une question sur des sommes de type Dedekind ; les détails sont aux [§9 et §10 du théorème](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit) et dans les [notes des agents](research/11-parallel-agents/README.md). Toute idée est bienvenue dans une issue.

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
