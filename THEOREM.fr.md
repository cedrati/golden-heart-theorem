# Le théorème du cœur d'or : énoncé et preuve

*[English version](THEOREM.md)* · *Olivier Cedrati et Claude (Anthropic), 28 décembre 2026.*

**Statut :** le théorème du §2, le cas doré (§4), le critère (§6), la congruence (§7) et les familles du §8 sont **vérifiés par Lean** ([fichiers](lean/README.md)). Ce qui est seulement calculé ou conjecturé est signalé. Relu par des IA seulement.

## 1. Le cadre

**La représentation.** On pose <i>δ</i> = <i>u</i> − <i>u</i><sup>−1</sup> et <i>N</i><sub>6</sub> = <i>δ</i><sup>2</sup> + 1. Soient <i>S</i>,<i>T</i> les générateurs habituels de SL<sub>2</sub>(ℤ) et

<p align="center"><img src="figures/formulas/8e145d88a7.svg" width="339" alt="\rho(S)=\begin{pmatrix}0&amp;-1\cr 1&amp;0\end{pmatrix},\quad \rho(T)=\begin{pmatrix}u&amp;1\cr 0&amp;u^{-1}\end{pmatrix}"></p>

et les deux vecteurs

<p align="center"><img src="figures/formulas/c6acab16ba.svg" width="218" alt="e_1=\begin{pmatrix}1\cr 0\end{pmatrix},\quad w=\begin{pmatrix}1\cr -\delta\end{pmatrix}"></p>

À une normalisation près, c'est la représentation de Burau réduite du groupe de tresses à trois brins, et le groupe modulaire <i>q</i>-déformé de Morier-Genoud et Ovsienko, avec <i>q</i> = <i>u</i><sup>2</sup>.

**Les deux polynômes.** Pour <i>γ</i> dans SL<sub>2</sub>(ℤ) :
- Σ(<i>γ</i>) est le coefficient en bas à gauche de <i>ρ</i>(<i>γ</i>). Si la première colonne de <i>γ</i> est (<i>b</i>,<i>s</i>), c'est le **dénominateur quantique** de <i>b</i>/<i>s</i>, à une puissance de <i>u</i> près.
- <i>J</i>(<i>γ</i>) est la seconde coordonnée de <i>ρ</i>(<i>γ</i>)<i>w</i>. Si la première colonne de <i>γ</i> est (<i>a</i>,<i>s</i>), c'est le **polynôme de Jones** du nœud rationnel <i>s</i>/(−<i>a</i>), à une unité et un changement de variable près (Lawrence et Rosenstein, théorème 4.2).

**Notations.** On utilise <i>L</i> = <i>ST</i><sup>−1</sup><i>S</i><sup>−1</sup> et une matrice <i>K</i><sub>0</sub> :

<p align="center"><img src="figures/formulas/5b2de8a8b9.svg" width="280" alt="L=\begin{pmatrix}1&amp;0\cr 1&amp;1\end{pmatrix},\quad K_0=\begin{pmatrix}\delta&amp;1\cr 1&amp;-\delta\end{pmatrix}"></p>

Pour une matrice <i>g</i>, <i>g̃</i> est <i>g</i> dont on a échangé les deux lignes et les deux colonnes. Donc <i>T̃</i> = <i>L</i>.

## 2. Le théorème

On fixe un entier <i>p</i>. On pose <i>R</i> = <i>TL</i><sup>−<i>p</i></sup> et

<p align="center"><img src="figures/formulas/2b82f9ccfe.svg" width="272" alt="P=L^p\thinspace T\thinspace L^{-p},\quad P'=R\thinspace T\thinspace R^{-1}"></p>

Ce sont deux copies de <i>T</i>, centrées en 1/<i>p</i> et en (<i>p</i> − 1)/<i>p</i>.

**Paires permises.** Ce sont les paires (<i>g</i>,<i>g</i>′) obtenues à partir des deux paires de départ
- (1,1) (premier type),
- (<i>L</i><sup><i>p</i></sup>, <i>R</i>) (second type),

par trois mouvements :

<p align="center"><img src="figures/formulas/2ba1c3e4b4.svg" width="225" alt="\begin{aligned} (g,\ g')&amp;\to(T^{\pm1}g,\ T^{\pm1}g')\cr (g,\ g')&amp;\to(P^{\pm1}g,\ P'^{\pm1}g')\cr (g,\ g')&amp;\to(g\thinspace T^n,\ g'\thinspace T^n) \end{aligned}"></p>

> **Théorème.** Pour toute paire permise (<i>g</i>,<i>g</i>′), on pose
> 
> 
> <p align="center"><img src="figures/formulas/3f0a5d3a3d.svg" width="244" alt="\begin{aligned} A=g'^{-1}\thinspace S^{-1}\cdot L^{p-1}T\cdot\tilde g\thinspace ST\cr B=g'^{-1}\thinspace S^{-1}\cdot T^{p+1}\cdot g \end{aligned}"></p>
> 
> 
> Alors <i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup> Σ(<i>B</i>). Plus précisément,
> 
> 
> <p align="center"><img src="figures/formulas/47f1fa66be.svg" width="248" alt="\rho(A)\thinspace w=\lambda\thinspace e_1+u^{-1}\thinspace\rho(B)\thinspace e_1"></p>
> 
> 
> où le reste est <i>λ</i> = <i>J</i>(<i>L</i><sup><i>p</i></sup>) pour le premier type et <i>λ</i> = <i>u</i><sup>−1</sup><i>J</i>(<i>L</i><sup>−<i>p</i></sup>) pour le second.

**En mots.** Les blocs du milieu, <i>L</i><sup><i>p</i> − 1</sup><i>T</i> et <i>T</i><sup><i>p</i> + 1</sup>, sont le **cœur** : ils donnent le motif

<p align="center"><img src="figures/formulas/a1bd9fc0b4.svg" width="346" alt="[x+p-1,\ 1,\ x]\quad\longleftrightarrow\quad[x,\ x+p+1]"></p>

où <i>x</i> est absorbé par les mouvements avec <i>T</i>. Les matrices <i>g</i> et <i>g</i>′ sont les deux **bords**. Le reste <i>J</i>(<i>L</i><sup><i>p</i></sup>) est, à une unité et au miroir près, le polynôme de Jones de l'entrelacs torique <i>T</i>(2,<i>p</i>). Pour lire <i>A</i> et <i>B</i> comme un nœud et une fraction, on les multiplie par des puissances de <i>T</i> de façon que les coefficients en bas à droite soient entre 0 et <i>s</i> ; cela change seulement les deux côtés par la même puissance de <i>u</i>.

## 3. La preuve

**Étape 1. Une torsion.** Pour tout <i>g</i>, <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub> <i>ρ</i>(<i>g</i>). Il suffit de le vérifier sur <i>S</i> et <i>T</i>. De plus, <i>ρ</i>(<i>ST</i>)<i>w</i> = <i>u</i><sup>−1</sup><i>K</i><sub>0</sub><i>e</i><sub>1</sub>.

**Étape 2. La matrice Λ.** On pose <i>X</i> = <i>u</i><sup><i>p</i></sup> et

<p align="center"><img src="figures/formulas/2b7e6b34c7.svg" width="323" alt="\Lambda=\rho(S)^{-1}\bigl(\rho(L^{p-1}T)K_0-\rho(T^{p+1})\bigr)."></p>

Un calcul direct donne une matrice triangulaire supérieure :

<p align="center"><img src="figures/formulas/78ca639c4f.svg" width="174" alt="\Lambda=\begin{pmatrix}u\thinspace\alpha&amp;\kappa\cr 0&amp;u^{-1}\beta\end{pmatrix}"></p>

avec

<p align="center"><img src="figures/formulas/568d3c298e.svg" width="191" alt="\begin{aligned} \alpha=\frac{X-N_6X^{-1}}{\delta}\cr \beta=\frac{N_6X-X^{-1}}{\delta}\cr \kappa=\frac{Xu^{-2}-X^{-1}u^{2}}{\delta} \end{aligned}"></p>

En <i>u</i> = 1, elle devient une translation (pour <i>p</i> ≠ 0) :

<p align="center"><img src="figures/formulas/91965d5b37.svg" width="304" alt="\Lambda=\begin{pmatrix}p&amp;p-2\cr 0&amp;p\end{pmatrix},\quad z\mapsto z+\frac{p-2}{p}"></p>

**Étape 3. L'assemblage.** Pour **tous** <i>g</i> et <i>g</i>′, les étapes 1 et 2 donnent

<p align="center"><img src="figures/formulas/eda6d1200d.svg" width="366" alt="\rho(A)w-u^{-1}\rho(B)e_1=u^{-1}\rho(g')^{-1}\thinspace\Lambda\thinspace\rho(g)e_1."></p>

Le théorème est donc vrai dès que Λ<i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> = <i>c</i> <i>ρ</i>(<i>g</i>′)<i>e</i><sub>1</sub> pour un scalaire <i>c</i>, et alors <i>λ</i> = <i>u</i><sup>−1</sup><i>c</i>.

**Étape 4. Les paires permises vérifient cette condition.**
- *Départ.* Λ<i>e</i><sub>1</sub> est un multiple de <i>e</i><sub>1</sub>, et Λ<i>ρ</i>(<i>L</i><sup><i>p</i></sup>)<i>e</i><sub>1</sub> est un multiple de <i>ρ</i>(<i>R</i>)<i>e</i><sub>1</sub>.
- *Mouvements.* Λ<i>ρ</i>(<i>T</i>) = <i>ρ</i>(<i>T</i>)Λ et Λ<i>ρ</i>(<i>P</i>) = <i>ρ</i>(<i>P</i>′)Λ. La condition est donc conservée quand on multiplie <i>g</i> et <i>g</i>′ à gauche par <i>T</i> et <i>T</i>, ou par <i>P</i> et <i>P</i>′. Multiplier à droite par <i>T</i><sup><i>n</i></sup> multiplie seulement <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> et <i>ρ</i>(<i>g</i>′)<i>e</i><sub>1</sub> par la même puissance de <i>u</i>. ∎

**Ce qu'est Λ.** Un **entrelaceur** : la représentation <i>ρ</i>, restreinte au groupe engendré par <i>T</i> et <i>P</i>, et restreinte au groupe engendré par <i>T</i> et <i>P</i>′, est la même au changement de base Λ près. Les deux groupes se déduisent l'un de l'autre par une translation de (<i>p</i> − 2)/<i>p</i>, qui n'est pas dans SL<sub>2</sub>(ℤ) pour <i>p</i> ≥ 3.

## 4. Le cas doré, p = 1

Pour <i>p</i> = 1, Λ = <i>ρ</i>(<i>T</i><sup>−1</sup>). Donc la paire (<i>g</i>,<i>T</i><sup>−1</sup><i>g</i>) vérifie la condition de l'étape 3 pour **tout** <i>g</i>, et pas seulement pour les paires permises du §2, et le reste est une puissance de <i>u</i> : le nœud trivial.

> **Théorème (cas doré).** Soit <i>a</i>(<i>a</i> + 1) − <i>bs</i> = 1. Il existe un <i>g</i> tel que, avec <i>p</i> = 1 et <i>g</i>′ = <i>T</i><sup>−1</sup><i>g</i>, on ait
> 
> 
> <p align="center"><img src="figures/formulas/ee3b855fc8.svg" width="197" alt="A\thinspace T^{-1}=\begin{pmatrix}a&amp;b\cr s&amp;a+1\end{pmatrix}"></p>
> 

De plus, la première colonne de <i>B</i> est (<i>a</i> − 1,<i>s</i>) : la fraction est (<i>a</i> − 1)/<i>s</i>.

La condition <i>a</i>(<i>a</i> + 1) ≡ 1 (mod <i>s</i>) est l'équation de 1/<i>φ</i>, l'inverse du nombre d'or. Le [théorème doré](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.fr.md) est donc le cas <i>p</i> = 1, sans rien oublier.

*Preuve.* Avec la réflexion <i>ḡ</i> (la conjugaison par diag(1,−1)), on a <i>g̃</i> = <i>SḡS</i><sup>−1</sup>. Cela donne <i>AT</i><sup>−1</sup> = <i>g</i><sup>−1</sup>(<i>TS</i><sup>−1</sup><i>TS</i>)<i>ḡ</i>. La matrice <i>TS</i><sup>−1</sup><i>TS</i> est <i>kUk̄</i><sup>−1</sup> avec <i>U</i> = <i>ST</i> et <i>k</i> = <i>T</i><sup>−1</sup><i>S</i>, donc <i>AT</i><sup>−1</sup> = <i>hUh̄</i><sup>−1</sup> avec <i>h</i> = <i>g</i><sup>−1</sup><i>k</i>. Toute matrice comme dans l'énoncé, de déterminant 1, a cette forme : c'est un fait classique (nombre de classes un pour ℤ[<i>φ</i>], avec une unité de norme −1), prouvé en Lean par une descente d'Euclide. ∎

## 5. La règle sur les fractions continues

Nous avons d'abord trouvé les bords permis dans une table. Pour <i>p</i> ≥ 3, les deux bords ont le numérateur <i>N</i> = <i>pM</i>. Le bord droit est <i>N</i>/(<i>M</i> + <i>e</i>). Le bord gauche, lu dans l'autre sens, est <i>N</i>/<i>l</i> avec <i>N</i> − <i>l</i> = <i>M</i> − <i>e</i>. Les deux fractions doivent être réduites.

> **Règle.** La coïncidence a lieu, pour tout <i>x</i>, exactement quand <i>M</i>/<i>e</i> est dans l'orbite de 1/0 sous le groupe <i>G</i><sub><i>p</i></sub> engendré par <i>S</i> et <i>T</i><sup><i>p</i></sup> ; autrement dit, quand <i>M</i>/<i>e</i> a une fraction continue signée dont toutes les entrées sont des multiples de <i>p</i>.

- **C'est la même condition qu'au §2** (**prouvé** sur papier). Le changement de coordonnée <i>z</i> ↦ <i>pz</i> − 1 envoie <i>T</i> sur <i>T</i><sup><i>p</i></sup> et <i>P</i> sur <i>L</i><sup>−<i>p</i></sup>. Le groupe engendré par <i>T</i><sup><i>p</i></sup> et <i>L</i><sup><i>p</i></sup> est d'indice 2 dans <i>G</i><sub><i>p</i></sub>, au signe près, et <i>S</i> échange les deux générateurs, au signe près. Les deux orbites du §2, celles de ∞ et de 1/<i>p</i>, forment donc ensemble l'orbite de ∞ sous <i>G</i><sub><i>p</i></sub>. La relation entre les deux bords, <i>l</i> = <i>M</i> + <i>e</i> + (<i>p</i> − 2)<i>M</i>, est l'action de Λ en <i>u</i> = 1.
- **La lecture des bords comme <i>g</i> et <i>g</i>′** est **calculée**, pas rédigée comme une preuve. Pour 3 ≤ <i>p</i> ≤ 7, la règle a été testée sur 27 737 paires de bords : 855 coïncidences, 26 882 échecs, aucune exception (trois valeurs de <i>x</i>, modulo un grand nombre premier). Sur un échantillon, 700 égalités ont été vérifiées exactement.
- **Qu'il n'y ait pas d'autres bords** est **conjecturé**. Calculé pour tous les dénominateurs jusqu'à 3 000, pour 3 ≤ <i>p</i> ≤ 12.

## 6. Quand une telle matrice existe-t-elle ?

Soient <i>c</i> = <i>g</i>·∞ et <i>c</i>′ = <i>g</i>′·∞ deux fractions, et <i>P</i><sub><i>c</i></sub> = <i>gTg</i><sup>−1</sup>. On note Σ(<i>c</i>) et <i>J</i>(<i>c</i>) les deux polynômes de <i>g</i>, et <i>J̄</i> le polynôme <i>J</i> où l'on échange <i>u</i> et <i>u</i><sup>−1</sup> (l'image miroir).

> **Critère.** Il existe une matrice inversible qui commute à <i>ρ</i>(<i>T</i>) et transporte <i>ρ</i>(<i>P</i><sub><i>c</i></sub>) sur <i>ρ</i>(<i>P</i><sub><i>c</i>′</sub>) si et seulement si
> 
> 
> <p align="center"><img src="figures/formulas/0c4377db20.svg" width="203" alt="J(c)\thinspace\bar J(c)=J(c')\thinspace\bar J(c')"></p>
> 
> 
> Dans la base (<i>e</i><sub>1</sub>,<i>w</i>) de vecteurs propres de <i>ρ</i>(<i>T</i>), c'est alors, à un facteur près,
> 
> 
> <p align="center"><img src="figures/formulas/ca18f43cad.svg" width="267" alt="\Lambda=\begin{pmatrix}\bar J(c')\thinspace\Sigma(c)&amp;0\cr 0&amp;\bar J(c)\thinspace\Sigma(c')\end{pmatrix}"></p>
> 

*Preuve.* Une matrice commute à <i>ρ</i>(<i>T</i>) exactement quand elle est diagonale dans cette base. La trace de <i>ρ</i>(<i>T</i>)<i>ρ</i>(<i>P</i><sub><i>c</i></sub>) vaut 2 − <i>J</i>(<i>c</i>)<i>J̄</i>(<i>c</i>), donc la condition est nécessaire. Pour la matrice ci-dessus, Λ<i>ρ</i>(<i>P</i><sub><i>c</i></sub>) − <i>ρ</i>(<i>P</i><sub><i>c</i>′</sub>)Λ vaut <i>J</i>(<i>c</i>)<i>J̄</i>(<i>c</i>) − <i>J</i>(<i>c</i>′)<i>J̄</i>(<i>c</i>′) fois une matrice de rang un, donc la condition est suffisante. La matrice est inversible, sur les fractions rationnelles en <i>u</i>, parce que <i>J</i>, <i>J̄</i> et Σ ne sont pas nuls : en <i>u</i> = 1, ils valent le dénominateur, au signe près. ∎

**Ce critère est proche de résultats connus.** Pour les nœuds à deux ponts, <i>JJ̄</i> détermine le polynôme <i>Q</i>, et réciproquement (Kanenobu, 1989) ; la condition dit donc « même polynôme <i>Q</i> ». Voir [PRIOR-WORK.md](PRIOR-WORK.md).

**Une matrice ne suffit pas.** Pour obtenir des coïncidences, il faut aussi un point de départ, comme le cœur du §2. L'existence de Λ seule n'en donne aucune.

## 7. Une condition nécessaire pour toute coïncidence

> **Théorème.** Soit <i>s</i> ≠ 0. Si <i>J</i>(<i>γ</i>) = ±<i>u</i><sup><i>k</i></sup> Σ(<i>γ</i>′), où les premières colonnes de <i>γ</i> et <i>γ</i>′ sont (<i>a</i>,<i>s</i>) et (<i>b</i>,<i>s</i>), alors <i>s</i> divise (<i>a</i> − <i>b</i>)<i>ab</i> + <i>a</i> + <i>b</i>. Autrement dit,
> 
> 
> <p align="center"><img src="figures/formulas/369f9c6c1a.svg" width="233" alt="a+a^\ast\equiv b-b^\ast \pmod s"></p>
> 
> 
> où l'étoile est l'inverse modulo <i>s</i>.

Le côté gauche est la trace de <i>γ</i>. Chaque polynôme porte un tel nombre dans sa pente en <i>u</i> = 1. Le même argument donne <i>a</i> + <i>a</i><sup>∗</sup> ≡ <i>c</i> + <i>c</i><sup>∗</sup> pour deux nœuds, et <i>b</i> − <i>b</i><sup>∗</sup> ≡ <i>d</i> − <i>d</i><sup>∗</sup> pour deux fractions. La condition n'est pas suffisante.

## 8. D'autres cœurs, et des questions ouvertes

**Le cœur général** (**vérifié par Lean**, `seed_laurent`). Les étapes 3 et 4 marchent pour deux blocs du milieu quelconques. Chaque paire de blocs donne donc sa propre matrice Λ, et ses propres familles quand cette matrice est un entrelaceur.

**Un second cœur, avec la même Λ** (**vérifié par Lean**, `six_laurent`). Une autre paire de blocs donne exactement (<i>u</i><sup>2</sup> + <i>u</i><sup>−2</sup>)Λ, où Λ est la matrice de <i>p</i> = 3. Il a donc les mêmes paires permises, et son reste est multiplié par <i>u</i><sup>2</sup> + <i>u</i><sup>−2</sup>, le polynôme de l'entrelacs de Hopf.

**Sept autres cœurs sont connus** (le premier est celui ci-dessus ; les familles des six autres sont maintenant **vérifiées par Lean** aussi, `NewHearts.lean`). En dessous de 30 000, pour <i>a</i> − <i>b</i> = <i>p</i> entre 3 et 9, il y a 741 coïncidences. Le théorème en donne 516, et ces cœurs donnent les 225 autres :

| Pas, à un entier près | Nombre de cas | Reste |
| --- | --- | --- |
| 1/3, le second cœur | 71 | le produit des polynômes de <i>T</i>(2,2) et de <i>T</i>(2,3) |
| 2/3 | 10 | pas un entrelacs torique |
| 1/2 | 8 | pas un entrelacs torique |
| 6/7 | 97 | le polynôme du nœud rationnel 7/2 |
| 3/4 | 16 | pas un nœud rationnel |
| 8/9 | 20 | pas un nœud rationnel |
| 5/9 | 3 | pas un nœud rationnel |

**Les quatre derniers ont été trouvés en dernier.** Un exemple est le nœud 89/(−27) avec la fraction 20/89 ; il vient de la paire 19/(−11) et 4/19. Pour chacun de ces cœurs, le groupe engendré par <i>T</i> et quelques copies entrelacées de <i>T</i>, appliqué à un petit nombre de points de départ, redonne tous les cas (**calculé**).

**Chaque coïncidence connue est le début d'une famille infinie** (**vérifié par Lean**, `EveryFamily.lean`). Prenons une coïncidence, avec ses deux matrices <i>g</i><sub>1</sub>, <i>g</i><sub>2</sub> et <i>X</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> − <i>ρ</i>(<i>g</i><sub>2</sub>). Si deux matrices entières <i>p</i>, <i>q</i> vérifient <i>Xρ</i>(<i>p</i>) = <i>ρ</i>(<i>q</i>)<i>X</i>, alors les paires (<i>p</i><sup><i>n</i></sup>,<i>q</i><sup><i>n</i></sup>) donnent une coïncidence pour chaque <i>n</i>. Un petit programme vérifie cette égalité avec des polynômes exacts, et Lean prouve que ce programme est correct (`family_of_good`). Il a été appliqué à deux listes :

| Liste | Coïncidences | Ce que Lean prouve pour chacune |
| --- | --- | --- |
| <i>s</i> sous 3 000, une par polynôme | 767 | c'est le premier terme d'une famille infinie, aux dénominateurs croissants |
| <i>s</i> sous 30 000 et <i>a</i> − <i>b</i> entre 3 et 9 | 741 | la même chose |

Lean ne dit pas que ces listes sont complètes. Cela vient des recherches (**calculé**).

> **Conjecture.** Toute coïncidence entre un polynôme de Jones et un dénominateur quantique appartient à une famille infinie, portée par un entrelaceur qui agit comme une translation rationnelle.

**Ouvert.**
1. Y a-t-il d'autres bords pour le cœur du §2 ? Nous conjecturons que non.
2. Toute coïncidence entre un polynôme de Jones et un dénominateur quantique vient-elle d'un cœur et d'un entrelaceur ? En dessous de 3 000, il y a 767 classes. Les 518 à reste torique sont toutes expliquées. Les 249 autres ont leur propre point de départ et une famille infinie (**vérifié par Lean** pour chacune). Il manque une preuve pour tout <i>s</i>.

**Un motif** (**calculé**, 767 classes sur 767). Le point <i>c</i> où l'entrelacement a lieu peut toujours être trouvé avec le dénominateur <i>s</i> <i>q</i> ou 2<i>s</i> <i>q</i>, où <i>s</i> est le dénominateur de la paire de départ et <i>q</i> celui de la translation. Pour 395 classes, <i>c</i> est la fraction <i>b</i>/<i>s</i> de la paire de départ elle-même, décalée d'un multiple de 1/<i>m</i>. Nous ne savons pas pourquoi ; ce pourrait être le chemin vers une preuve de la conjecture.
3. Quelles paires de fractions ont un point de départ, et pas seulement une matrice Λ ?
4. Y a-t-il une raison topologique, sur les nœuds eux-mêmes ?
