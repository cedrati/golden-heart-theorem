# Le théorème du cœur d'or : énoncé et preuve

*[English version](THEOREM.md)* · *Olivier Cedrati et Claude (Anthropic), 28 décembre 2026.*

**Statut :** le théorème du §2, le cas doré (§4), le critère (§6), la congruence (§7) et le théorème du §8 sont **vérifiés par Lean** ([fichiers](lean/README.md)). Ce qui est seulement calculé ou conjecturé est signalé. Relu par des IA seulement.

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

## 8. Toute coïncidence est le début d'une famille infinie

C'était une conjecture, énoncée après les recherches du §9. C'est maintenant un théorème, **vérifié par Lean** (`Germination.lean`).

> **Théorème (germination).** Soient <i>A</i> et <i>B</i> deux matrices entières de déterminant 1 telles que
> 
> 
> <p align="center"><img src="figures/formulas/6b1c19ba19.svg" width="169" alt="J(A)=u^{-1}\thinspace\Sigma(B),"></p>
> 
> 
> de premières colonnes (<i>a</i>,<i>s</i>) et (<i>b</i>,<i>s</i>), avec |<i>s</i>| &gt; 2. Alors (<i>A</i>,<i>B</i>) est le premier terme d'une famille infinie de coïncidences, avec une infinité de dénominateurs. La famille est portée par une matrice <i>X</i> qui commute avec <i>ρ</i>(<i>T</i>). En <i>u</i> = 1, <i>X</i> est la translation de <i>t</i>/<i>m</i>, où <i>m</i> = <i>a</i> − <i>b</i> ≠ 0 et <i>t</i> est un entier.

Si les deux polynômes ne sont égaux qu'à une unité ±<i>u</i><sup><i>k</i></sup> près, on remplace <i>B</i> par ±<i>T</i><sup><i>j</i></sup><i>B</i> pour un <i>j</i> convenable : la fraction ne change que d'un entier.

*Preuve.* Posons <i>g</i><sub>1</sub> = <i>A</i>(<i>ST</i>)<sup>−1</sup>, <i>g</i><sub>2</sub> = <i>B</i> et <i>X</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> − <i>ρ</i>(<i>g</i><sub>2</sub>).

**Étape 1. Une coïncidence est un zéro.** D'après l'étape 1 du §3, le coin inférieur gauche de <i>X</i> est <i>uJ</i>(<i>A</i>) − Σ(<i>B</i>). Il est donc nul.

**Étape 2. Le miroir donne le reste.** Notons par une barre l'échange de <i>u</i> et <i>u</i><sup>−1</sup>, et posons

<p align="center"><img src="figures/formulas/d9ecb4e8bb.svg" width="147" alt="F=\begin{pmatrix}1&amp;-\delta\cr\delta&amp;1\end{pmatrix}."></p>

Pour toute matrice <i>g</i>,

<p align="center"><img src="figures/formulas/23efc093b7.svg" width="489" alt="\overline{\rho(g)}\thinspace F=F\rho(g),\qquad \overline{K_0}\thinspace F=FK_0,\qquad\text{donc}\quad\overline{X}\thinspace F=FX."></p>

L'égalité <i>X</i><sub>21</sub> = 0 est une égalité de polynômes, donc elle reste vraie quand on échange <i>u</i> et <i>u</i><sup>−1</sup> : on a aussi <i>X̄</i><sub>21</sub> = 0. La deuxième ligne de la dernière égalité donne alors <i>X̄</i><sub>22</sub> = <i>X</i><sub>11</sub> et <i>X̄</i><sub>22</sub> = <i>δX</i><sub>12</sub> + <i>X</i><sub>22</sub>. Donc <i>X</i><sub>11</sub> − <i>X</i><sub>22</sub> = <i>δX</i><sub>12</sub>, ce qui dit exactement que <i>X</i> commute avec <i>ρ</i>(<i>T</i>).

**Étape 3. Le point de germination.** Posons <i>h</i> = <i>g</i><sub>2</sub><sup>−1</sup><i>g</i><sub>1</sub> et

<p align="center"><img src="figures/formulas/c384d24306.svg" width="334" alt="P=h\thinspace\tilde T\thinspace h^{-1},\qquad Q=g_1\thinspace\widetilde{(g_2^{-1}Tg_2)}\thinspace g_1^{-1}."></p>

Soient <i>Y</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> et <i>G</i> = <i>ρ</i>(<i>g</i><sub>2</sub>), donc <i>X</i> = <i>Y</i> − <i>G</i>. Alors <i>XG</i><sup>−1</sup><i>Y</i> = <i>YG</i><sup>−1</sup><i>X</i>, car les deux valent <i>YG</i><sup>−1</sup><i>Y</i> − <i>Y</i>. La règle <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub><i>ρ</i>(<i>g</i>) donne <i>ρ</i>(<i>P</i>)<i>G</i><sup>−1</sup><i>Y</i> = <i>G</i><sup>−1</sup><i>Yρ</i>(<i>T</i>) et <i>ρ</i>(<i>Q</i>)<i>Y</i> = <i>YG</i><sup>−1</sup><i>ρ</i>(<i>T</i>)<i>G</i>. Avec <i>Xρ</i>(<i>T</i>) = <i>ρ</i>(<i>T</i>)<i>X</i>, on obtient

<p align="center"><img src="figures/formulas/294dd1ec16.svg" width="528" alt="X\rho(P)\thinspace G^{-1}Y=XG^{-1}Y\rho(T),\qquad \rho(Q)X\thinspace G^{-1}Y=YG^{-1}X\rho(T)"></p>

Les deux membres de droite sont égaux. La matrice <i>G</i><sup>−1</sup><i>Y</i> est inversible, car det <i>K</i><sub>0</sub> = −(<i>δ</i><sup>2</sup> + 1) n'est pas nul. Donc <i>Xρ</i>(<i>P</i>) = <i>ρ</i>(<i>Q</i>)<i>X</i>.

**Étape 4. La famille.** D'après l'étape 3 du §3, les matrices

<p align="center"><img src="figures/formulas/31ad7679a2.svg" width="358" alt="A_n=Q^{-n}\thinspace g_1\thinspace\widetilde{P^n}\thinspace ST,\qquad B_n=Q^{-n}\thinspace g_2\thinspace P^n"></p>

vérifient <i>J</i>(<i>A</i><sub><i>n</i></sub>) = <i>u</i><sup>−1</sup>Σ(<i>B</i><sub><i>n</i></sub>) pour tout <i>n</i>.

**Étape 5. Elle ne s'arrête pas.** Le dénominateur de <i>A</i><sub><i>n</i></sub> et de <i>B</i><sub><i>n</i></sub> est <i>s</i> + <i>nα</i> − <i>n</i><sup>2</sup><i>m</i><sup>2</sup><i>s</i><sup>3</sup>, pour un entier <i>α</i>. Le coefficient de <i>n</i><sup>2</sup> n'est pas nul : si <i>m</i> = 0, les déterminants obligent <i>s</i> à diviser 2. ∎

**Des nœuds, pas seulement des dénominateurs** (**vérifié par Lean**, `Knots.lean`). Un dénominateur pair donne un entrelacs à deux composantes. Si <i>s</i> est impair, les termes de rang pair gardent un dénominateur impair, <i>s</i> + 2<i>nα</i> − 4<i>n</i><sup>2</sup><i>m</i><sup>2</sup><i>s</i><sup>3</sup>, et prennent une infinité de valeurs. Comme |<i>s</i>| est le déterminant du nœud rationnel <i>s</i>/(−<i>a</i>) (un invariant classique), la famille contient une infinité de nœuds rationnels distincts, et une infinité de fractions distinctes.

**Exemple.** La coïncidence 5/(−2) avec 1/5 donne 95/(−53) avec 54/95, puis 445/(−258) avec 259/445, et ainsi de suite. La coïncidence 19/(−7) avec 4/19 donne les dénominateurs 19, 51965, 227411...

**Le point de germination est explicite.** <i>P</i> fixe la fraction <i>h</i>·0, dont le dénominateur est exactement |<i>m</i>| <i>s</i>. Une recherche avait trouvé, pour 767 coïncidences, un point dont le dénominateur était lié à <i>s</i> et au pas. Pour 755 d'entre elles, le dénominateur trouvé est |<i>m</i>| <i>s</i> (**calculé**). Les 12 autres en ont un plus petit.

**Ce que le théorème ne dit pas.** Il part d'une coïncidence, et ne dit pas d'où viennent les premières. Il ne dit pas que la famille contient toutes les coïncidences qui ont la même matrice <i>X</i>.

## 9. Autres cœurs, et questions ouvertes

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

**Avant le théorème du §8**, le même énoncé a été vérifié cas par cas (**vérifié par Lean**, `EveryFamily.lean`). Prenons une coïncidence, avec ses deux matrices <i>g</i><sub>1</sub>, <i>g</i><sub>2</sub> et <i>X</i> = <i>ρ</i>(<i>g</i><sub>1</sub>)<i>K</i><sub>0</sub> − <i>ρ</i>(<i>g</i><sub>2</sub>). Si deux matrices entières <i>p</i>, <i>q</i> vérifient <i>Xρ</i>(<i>p</i>) = <i>ρ</i>(<i>q</i>)<i>X</i>, alors les paires (<i>p</i><sup><i>n</i></sup>,<i>q</i><sup><i>n</i></sup>) donnent une coïncidence pour chaque <i>n</i>. Un petit programme vérifie cette égalité avec des polynômes exacts, et Lean prouve que ce programme est correct (`family_of_good`). Il a été appliqué à deux listes :

| Liste | Coïncidences | Ce que Lean prouve pour chacune |
| --- | --- | --- |
| <i>s</i> sous 3 000, une par polynôme | 767 | c'est le premier terme d'une famille infinie, aux dénominateurs croissants |
| <i>s</i> sous 30 000 et <i>a</i> − <i>b</i> entre 3 et 9 | 741 | la même chose |

Lean ne dit pas que ces listes sont complètes. Cela vient des recherches (**calculé**).

**Deux conditions sur les premières graines** (**vérifié par Lean**, `Palindrome.lean` et `Seeds.lean`). Posons <i>h</i> = <i>g</i><sub>2</sub><sup>−1</sup><i>g</i><sub>1</sub>, comme au §8, et <i>M</i> = <i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub> − <i>I</i>. Les deux ne dépendent que de <i>h</i>, l'« ADN » de la coïncidence. Si (<i>A</i>,<i>B</i>) est une coïncidence, il existe des polynômes de Laurent <i>x</i> et <i>y</i>, avec <i>x</i>(1) = <i>a</i> − <i>b</i>, tels que

*le polynôme est une moitié multipliée par son miroir :*

<p align="center"><img src="figures/formulas/28369d977c.svg" width="218" alt="-\delta^2-\mathrm{tr}\bigl(\rho(h)K_0\bigr)=\bar x\thinspace x"></p>

*et l'idéal engendré par les coefficients de <i>M</i> est engendré par <i>x̄</i>, <i>y</i> et <i>x</i> :*

<p align="center"><img src="figures/formulas/d0c26831f8.svg" width="429" alt="\bigl(M_{11},M_{12},M_{21},M_{22}\bigr)=\bigl(\bar x,\ y,\ x\bigr),\qquad \delta\thinspace y=\bar x-x"></p>

Le membre de gauche de la première égalité est toujours un palindrome ; la condition dit qu'il se sépare en une moitié et son image dans le miroir. *Preuve.* <i>ρ</i>(<i>g</i><sub>2</sub>)<i>M</i> = <i>X</i>, qui est triangulaire de diagonale (<i>x̄</i>,<i>x</i>) d'après le §8. La première condition est det <i>X</i>. Pour la seconde, <i>ρ</i>(<i>g</i><sub>2</sub>) est inversible, donc <i>M</i> et <i>X</i> ont le même idéal de coefficients. ∎

La matrice <i>hW</i> a pour déterminant −1 et pour trace −(<i>a</i> − <i>b</i>)<sup>2</sup> ; pour chaque écart <i>a</i> − <i>b</i>, il n'y a donc qu'un nombre fini de classes. Ce que donnent les deux conditions (elles sont **vérifiées par Lean** ; savoir si une classe les remplit est **calculé**) :

| <i>a</i> − <i>b</i> | Classes | Échouent à une condition | Passent les deux | Passent les deux et donnent des coïncidences |
| --- | --- | --- | --- | --- |
| 1 à 26 | 665 | 563 : exclues | 102 | 102 |
| 27 à 34, prédit avant la recherche | 644 | 578 : exclues | 66 | 64 trouvées ; 2 pas trouvées jusqu'à 100 000 |

Pour <i>a</i> − <i>b</i> de 1 à 26, les deux conditions donnent exactement les classes qui ont des coïncidences. Pour 27 à 34, les prédictions ont été écrites avant la recherche, et 64 des 66 ont été confirmées ; les deux autres sont les classes (1,9,11,2,2) et (1,2,2,11,9) de l'écart 28, qui ressemblent aux classes confirmées. Pour chacune des 166 classes qui donnent des coïncidences, une coïncidence est vérifiée avec des polynômes de Laurent exacts ([liste](research/10-first-seeds/coincidences.tsv) ; **calculé**, pas Lean), et le plus petit point de départ trouvé a un dénominateur d'au plus 13 fois <i>a</i> − <i>b</i>. Pour les deux classes de l'écart 28, il n'y en a aucun jusqu'à 100 000, soit environ 3 600 fois <i>a</i> − <i>b</i> (pour (1,9,11,2,2) : 1,56 milliard de candidates dans les cinq rotations du mot, chaque fois avec |<i>c</i>| ≤ 3 ; pour le miroir (1,2,2,11,9) : de même, aussi jusqu'à 100 000). Ces deux classes sont le miroir l'une de l'autre (le mot lu à l'envers), et dans la table une classe et son miroir ont toujours le même statut (une observation, pas un théorème). Leur moitié est un polynôme irréductible de degré 13, et pour les cinq rotations du mot, la fraction imposée échoue exactement (un polynôme non nul ; **calculé** avec des polynômes exacts, et retrouvé indépendamment par ChatGPT). Nous avions d'abord conjecturé que les deux conditions sont aussi suffisantes, mais ces deux classes rendent cela douteux : il manque peut-être une troisième condition. Les 21 classes que la première condition laissait ouvertes échouent toutes à la seconde.

**Pourquoi une classe est exclue.** Le plus souvent, la raison est élémentaire (**vérifié par Lean** sous forme générale, `Sterile.lean`). Pour <i>u</i> sur le cercle unité, det <i>M</i> = |<i>x</i>|<sup>2</sup>, donc il ne peut pas être négatif : cela exclut 1 095 des 1 141 classes. Dans un corps fini où <i>u</i><sup>−1</sup> est le conjugué de <i>u</i>, si det <i>M</i> = 0, alors <i>x</i>, <i>x̄</i> et <i>y</i> s'annulent ensemble, donc <i>M</i> = 0 : cela en exclut 8 de plus, et 22 autres avec le même argument sur <i>u</i><sup>2</sup> (cette variante est seulement écrite ici, pas dans Lean). Les 16 autres demandent la comparaison des idéaux. La raison pour chaque classe est dans une [table en texte simple](research/10-first-seeds/classes.tsv).

**La forme exacte de la question** (**vérifié par Lean**, `Converse.lean`). Notons <i>v</i><sub><i>c</i></sub> = <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> le vecteur quantique de la fraction <i>c</i> = <i>g</i>·∞. Alors :

<p align="center"><img src="figures/formulas/e674d35f5c.svg" width="804" alt="h\ \text{est l'ADN d'une coïncidence}\iff M e_1=z\thinspace v_c\ \text{pour une fraction }c\text{ et un polynôme de Laurent }z"></p>

La coïncidence est alors <i>g</i><sub>2</sub> = <i>g</i><sup>−1</sup>, <i>g</i><sub>1</sub> = <i>g</i><sup>−1</sup><i>h</i>, et <i>z</i> = <i>x̄</i>. Deux faits le permettent : une coïncidence est exactement un coin nul (<i>J</i>(<i>g</i><sub>1</sub><i>ST</i>) − <i>u</i><sup>−1</sup>Σ(<i>g</i><sub>2</sub>) = <i>u</i><sup>−1</sup><i>X</i><sub>21</sub>), et <i>ρ</i> ne dépend que de la matrice entière (`Presentation.lean`). Changer <i>h</i> dans sa classe conjugue <i>M</i> par un <i>ρ</i>(<i>g</i>). Donc **une classe donne des coïncidences si et seulement si <i>Mv</i><sub><i>c</i></sub> est un multiple de <i>v</i><sub><i>c</i>′</sub> pour deux fractions <i>c</i> et <i>c</i>′**. En <i>u</i> = 1, <i>c</i>′ est fixé par <i>c</i> ; c'est exactement ce que testent les recherches, une fraction <i>c</i> à la fois. Ce qui manque pour la suffisance, c'est une raison pour laquelle une telle fraction existe quand les deux conditions sont remplies.

Les tests en des points n'ajoutent rien : aux racines de l'unité d'ordre 2<i>n</i> pour <i>n</i> ≤ 5, et exactement dans les corps finis 𝔽<sub><i>l</i></sub> pour <i>l</i> ≤ 71. Trois tests globaux ne séparent rien non plus : le groupe des classes du corps de la moitié <i>x</i> (trivial chaque fois qu’il est défini, pour les 168 classes qui passent les deux conditions), et les valeurs réelles de <i>u</i><sup>2</sup>, positives ou négatives. Ils n'excluent même pas les 16 classes que seuls les idéaux excluent ; une obstruction pour les deux classes ouvertes, s'il y en a une, doit donc être du même genre, globale. Une observation de plus (**calculé**) : 9 des 16 classes exclues par les idéaux ont un point, modulo un nombre premier, où la moitié <i>x</i> rencontre son miroir <i>x̄</i> hors du centre <i>u</i> = ±1 ; là, <i>δ</i> ≠ 0, et le miroir force <i>M</i> à s'annuler, ce qu'elle ne fait pas. Les 7 autres (écarts 18, 22, 30, 34) sont différentes : aux points où <i>x</i> rencontre <i>x̄</i>, <i>M</i> s'annule bien, et les idéaux diffèrent d'une façon qu'aucun point isolé ne montre. Les deux classes ouvertes ne rencontrent leur miroir qu'au centre, où <i>δ</i> = 0 et où le miroir ne dit rien. Si elles sont stériles, la raison est donc soit au centre, soit de ce second genre, global. Un test au centre (un développement autour de <i>u</i> = 1 modulo 7, 49 ou une puissance de 2) exclut toutes les classes stériles essayées pour lesquelles 7 divise <i>a</i> − <i>b</i>, sauf celles qu'excluent les idéaux, et aucune classe qui donne des coïncidences ; les deux classes ouvertes le passent, modulo 7 jusqu'à l'ordre 4, modulo 49 jusqu'à l'ordre 3, modulo 343 à l'ordre 2, et modulo 16 et 32 à l'ordre 3 (**calculé**). Les programmes sont dans [research/10-first-seeds](research/10-first-seeds/).

**Une cible précise** (six agents, [research/11-parallel-agents](research/11-parallel-agents/README.md)). Pour un <i>c</i> admissible, le déterminant croisé <i>D</i><sub><i>c</i></sub>(<i>u</i>) = det(<i>Mv</i><sub><i>c</i></sub>,<i>v</i><sub><i>c</i>′</sub>) s'annule toujours à l'ordre 2 en <i>u</i> = 1 ; le coefficient suivant est un entier <i>d</i><sub>2</sub>(<i>c</i>), une somme de type Dedekind–Rademacher, et une coïncidence force <i>d</i><sub>2</sub>(<i>c</i>) = 0. Pour la classe ouverte, <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 pour les 43 578 valeurs admissibles de <i>c</i> jusqu'au dénominateur 1 000 (**calculé**). Ses valeurs sont toutes des multiples de 240, et leur plus petite valeur absolue est 1 680, atteinte à répétition. Il suffirait donc de prouver que <i>d</i><sub>2</sub>(<i>c</i>) ne s'annule jamais, par exemple que |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680. C'est une question diophantienne précise, encore ouverte.

**Le miroir de <i>E</i>** (**vérifié par Lean**, `Mirror.lean`, théorème `mirror_D`). Le point <i>E</i>·<i>c</i> est la fraction du mot <i>hg̃S</i>, car <i>g̃</i> = <i>WgW</i>. Pour tous les mots <i>h</i>,<i>g</i>,<i>g</i>′ et tout <i>u</i> avec 1 + <i>δ</i><sup>2</sup> ≠ 0,
det(<i>Mv</i><sub><i>hg̃S</i></sub>, <i>v</i><sub><i>hg̃</i>′<i>S</i></sub>)(<i>u</i>) = − det(<i>Mv</i><sub><i>g</i></sub>, <i>v</i><sub><i>g</i>′</sub>)(<i>u</i><sup>−1</sup>).
Remplacer le couple (<i>c</i>,<i>c</i>′) par (<i>E</i>·<i>c</i>,<i>E</i>·<i>c</i>′) renverse donc le polynôme <i>D</i><sub><i>c</i></sub> (miroir <i>u</i> ↔ <i>u</i><sup>−1</sup>), au signe et à la puissance de <i>u</i> près, qui viennent du choix des mots. La preuve n'utilise que le miroir <i>F</i> du théorème de germination, la relation de jumelage <i>ρ</i>(<i>g̃</i>)<i>K</i><sub>0</sub> = <i>K</i><sub>0</sub><i>ρ</i>(<i>g</i>) et le fait que <i>M</i> commute avec <i>ρ</i>(<i>h</i>)<i>K</i><sub>0</sub>. Le zéro double en <i>u</i> = 1 est sa propre image dans le miroir, donc |<i>d</i><sub>2</sub>(<i>E</i>·<i>c</i>)| = |<i>d</i><sub>2</sub>(<i>c</i>)| (**vérifié par Lean**, `mirror_DL` et `mirror_d2` : dans ℤ[<i>u</i>,<i>u</i><sup>−1</sup>], si <i>D</i><sub><i>c</i></sub> = (<i>u</i> − 1)<sup>2</sup><i>Q</i> avec <i>d</i><sub>2</sub>(<i>c</i>) = <i>Q</i>(1), alors <i>D</i><sub><i>E</i>·<i>c</i></sub> = (<i>u</i> − 1)<sup>2</sup><i>Q</i>′ avec <i>Q</i>′(1) = −<i>Q</i>(1) ; le facteur <i>Q</i> est unique, `factor_unique` ; que <i>D</i><sub><i>c</i></sub> s'annule bien à l'ordre 2, donc que la factorisation existe, est maintenant aussi **vérifié par Lean**, `DoubleZero.lean`). La question se ramène donc aux orbites de <i>E</i> ; les 11 valeurs de <i>c</i> avec |<i>d</i><sub>2</sub>| = 1680 sous 1 000 se répartissent en 9 orbites différentes (**calculé**), et il n'y a pas d'autre symétrie : les matrices qui commutent avec <i>E</i> sont les ±<i>E</i><sup><i>k</i></sup> (**preuve écrite**).

**Une loi parabolique** ([research/11-parallel-agents/V](research/11-parallel-agents/V/PARABOLIC.md)). Soit <i>c</i><sub>0</sub> admissible, <i>P</i> la matrice parabolique qui le fixe et <i>t</i> = det(<i>f</i>,<i>f</i><sub>0</sub>). Alors <i>d</i><sub>2</sub>(<i>P</i><sup><i>k</i></sup><i>c</i>) = <i>d</i><sub>2</sub>(<i>c</i>) + <i>d</i><sub>2</sub>(<i>c</i><sub>0</sub>) <i>k</i><sup>2</sup><i>t</i><sup>2</sup> + <i>k</i> <i>s</i>(<i>c</i>,<i>c</i><sub>0</sub>) pour tout <i>k</i>, avec <i>s</i> indépendant de <i>k</i>. Une identité exacte entre polynômes est **vérifiée par Lean** (`parabolic_D`) ; le développement en <i>u</i> = 1 est une **preuve écrite**. La loi a été trouvée par le calcul par un agent, avec deux faits seulement **calculés** : si <i>d</i><sub>2</sub>(<i>c</i><sub>0</sub>) = 0, alors <i>P</i> est une symétrie exacte, comme dans toutes les classes fertiles testées ; pour la classe ouverte, on ne connaît pas de seconde symétrie de ce genre.

**Rationnels quantiques et espaces lenticulaires** ([research/11-parallel-agents](research/11-parallel-agents/README.md)). Nos vecteurs quantiques sont les <i>q</i>-rationnels de Morier-Genoud et Ovsienko : <i>ρ</i>(<i>g</i>)<i>e</i><sub>1</sub> donne [<i>g</i>·∞]<sub><i>q</i></sub> avec <i>q</i> = <i>u</i><sup>2</sup> (**vérifié par Lean**, `QRational.lean`). Le point <i>u</i> = 1 est <i>t</i> = −1 pour le polynôme de Jones, le point du déterminant. Avec <i>n</i> le déterminant commun des deux nœuds associés à <i>c</i>, et <i>S</i><sub>22</sub>(<i>a</i>,<i>n</i>) la somme sur <i>j</i> mod <i>n</i> de <i>B̄</i><sub>2</sub>(<i>j</i>/<i>n</i>)<i>B̄</i><sub>2</sub>(<i>aj</i>/<i>n</i>), on a <i>d</i><sub>2</sub> = ±[30<i>n</i><sup>2</sup>(<i>S</i><sub>22</sub>(<i>b</i>,<i>n</i>) − <i>S</i><sub>22</sub>(<i>a</i>,<i>n</i>)) − 2<i>n</i> + 2/<i>n</i>] (**preuve écrite**, vérifiée exactement sur des milliers de valeurs). Par une somme de cosécantes, cela compare les torsions de Reidemeister des deux espaces lenticulaires <i>L</i>(<i>n</i>,<i>a</i>) et <i>L</i>(<i>n</i>,<i>b</i>), les revêtements doubles ramifiés (**calculé**). Mais l'équation seule a des solutions accidentelles qui ne sont pas des coïncidences, la première pour <i>n</i> = 601 (**calculé**) : une preuve de <i>d</i><sub>2</sub> ≠ 0 doit utiliser la classe elle-même, pas seulement la taille ou l'arithmétique de ces sommes.

**La loi modulo 7** (**vérifié par Lean**, `L7Mod7.lean`). Pour la classe ouverte (1,9,11,2,2), <i>d</i><sub>2</sub> <i>n</i> ≡ 2 − 4<i>n</i><sup>2</sup> (mod 7), où <i>n</i> est le déterminant commun des deux nœuds ; donc <i>d</i><sub>2</sub> ≠ 0 sauf si <i>n</i> ≡ ±2 (mod 7). Une coïncidence ne pourrait apparaître que dans cette classe de restes, et |<i>d</i><sub>2</sub>| = 1680 = 240·7 y est la plus petite valeur non nulle.

**Parité** ([research/11-parallel-agents/E2](research/11-parallel-agents/E2/REPORT.md)). Si la somme du mot est paire (<i>E</i> mod 2 est une involution), alors <i>d</i><sub>2</sub>(<i>c</i>) est impair pour tout <i>c</i> admissible, donc la classe ne donne aucune coïncidence : cela couvre d'un coup 571 des 1 309 classes (**vérifié par Lean**, `E2Bridge.lean`, théorème `d2_odd` ; que « somme paire » signifie « involution modulo 2 » est une courte preuve écrite). Les jumelles ont une somme impaire et <i>E</i> ≡ <i>I</i> mod 2, et aucun invariant 2-adique de <i>E</i> ne peut les exclure (**preuve écrite**).

**Une recherche lointaine** ([research/11-parallel-agents/S2](research/11-parallel-agents/S2/REPORT.md)). En paramétrant les candidats par le déterminant commun <i>n</i> des deux nœuds, et en calculant <i>d</i><sub>2</sub> exactement en <i>O</i>(log <i>n</i>), il n'y a aucun zéro de <i>d</i><sub>2</sub>, donc aucune coïncidence, pour les deux classes ouvertes jusqu'à <i>n</i> = 10<sup>11</sup> : 516 767 887 candidats chacune (**calculé** ; la méthode retrouve toutes les coïncidences connues des classes fertiles essayées). La complétude de cette recherche est une **preuve écrite** (tout candidat est dans la classe de formes de l'agent T, et <i>n</i> est premier avec <i>a</i> − <i>b</i> = 28 ; [research/11-parallel-agents/CP](research/11-parallel-agents/CP/REPORT.md)), donc l'énoncé ne repose plus que sur des preuves et sur le calcul. Les valeurs de <i>d</i><sub>2</sub> tombent sur des niveaux discrets, tous multiples de 240 ; le niveau 0 n'apparaît jamais et |<i>d</i><sub>2</sub>| ≥ 1680 partout, alors que toutes les classes fertiles atteignent le niveau 0.

**Ouvert.**
1. Y a-t-il d'autres bords pour le cœur du §2 ? Nous conjecturons que non.
2. D'où viennent les premières coïncidences ? Deux conditions nécessaires sont connues (ci-dessus), ainsi que la forme exacte de la question (`Converse.lean`). Savoir si les deux conditions suffisent reste ouvert ; les deux classes de l'écart 28 sont le test.
3. Quelles paires de fractions ont un point de départ, et pas seulement une matrice Λ ?
4. Y a-t-il une raison topologique, sur les nœuds eux-mêmes ?

## 10. Synthèse, et ce qu'on en déduit

**En cinq points.**
1. Toute coïncidence <i>J</i>(<i>A</i>) = <i>u</i><sup>−1</sup>Σ(<i>B</i>) est le début d'une famille infinie (§8, **Lean**). Le recensement des premières coïncidences, pour <i>a</i> − <i>b</i> de 1 à 34, compte 1 309 classes : 166 donnent des coïncidences, 1 141 n'en donnent pas, et 2 sont ouvertes, les jumelles (1,9,11,2,2) et (1,2,2,11,9).
2. Tout se ramène à un seul entier <i>d</i><sub>2</sub>(<i>c</i>), qu'une coïncidence force à s'annuler. C'est une différence de deux sommes de Bernoulli (de type Dedekind) des deux nœuds, c'est-à-dire de deux « intensités » des espaces lenticulaires <i>L</i>(<i>n</i>,<i>a</i>) et <i>L</i>(<i>n</i>,<i>b</i>), qui ont le même groupe fondamental (**preuve écrite**).
3. Les lois locales sont démontrées : une somme du mot paire exclut la classe (571 classes, **Lean**) ; pour les jumelles, <i>d</i><sub>2</sub> ≠ 0 sauf si <i>n</i> ≡ ±2 (mod 7) (**Lean**).
4. Pour les jumelles, il n'y a aucune coïncidence avec <i>n</i> ≤ 10<sup>11</sup> (**calculé**, la complétude de la recherche est une preuve écrite).
5. Ce qui reste est global : les classes <i>n</i> ≡ ±2 (mod 7), au-delà de 10<sup>11</sup>.

**Déductions** (chacune dit son degré de certitude).
1. *Les zéros ne sont pas des accidents.* Dans toutes les classes fertiles testées, chaque zéro de <i>d</i><sub>2</sub> est une vraie coïncidence, à tous les ordres (3 059 sur 3 059 et 57 831 sur 57 831, **calculé**), et un vrai point de départ équivaut à une symétrie parabolique supplémentaire : <i>M</i> entrelace deux matrices paraboliques (**preuve écrite**). Un zéro est donc l'existence d'un objet algébrique, pas une valeur atteinte par hasard. Une heuristique qui traite <i>d</i><sub>2</sub> comme aléatoire (de l'ordre de 1 % par décade pour le niveau 0, [research/11-parallel-agents/HE](research/11-parallel-agents/HE/README.md)) est donc probablement trop pessimiste ; la stérilité des jumelles ressemble à une question de rigidité, pas de probabilité (**interprétation**).
2. *Tout ce qui est local se lit sur <i>m</i> = 28.* 28 = 2<sup>2</sup>·7 donne les lois en 2 (parité, modulo 16) et en 7, et 28<sup>4</sup> + 4 = 730·842 (identité de Sophie Germain <i>m</i><sup>4</sup> + 4 = (<i>m</i><sup>2</sup> − 2<i>m</i> + 2)(<i>m</i><sup>2</sup> + 2<i>m</i> + 2)) donne les premiers 5, 73 et 421 des groupes de classes. Les données 2-adiques ne dépendent que de <i>m</i>, que les jumelles partagent avec des classes fertiles (**preuve écrite**). Aucune preuve purement locale ne peut donc exister ; si les jumelles sont stériles, c'est un phénomène global, du genre des échecs du principe de Hasse (**déduction**).
3. *À l'intérieur d'une classe, tous les candidats se ressemblent.* Qu'un point (tr <i>X</i>,tr <i>G</i>,tr <i>XG</i>) de la surface de type Markov soit réalisable ne dépend que de la classe : aucun invariant de classe ne sépare les points de départ des autres (**preuve écrite**, agent MK). Une preuve doit regarder la forme des points de départ, pas la classe.
4. *Une stratégie en découle.* Les points de départ des classes fertiles ont des formes (leurs pompes, leurs traces, leur point sur la surface de type Markov). Pour la forme du plus petit point de départ de la classe fertile la plus proche, (1,1,1,2,1,2,1,2,6), les jumelles ne peuvent pas la réaliser, par un argument de groupe de classes (**preuve écrite**). Si les points de départ n'avaient qu'un nombre fini de formes, toutes exclues de cette façon, les jumelles seraient stériles (**stratégie ouverte**).
5. *L'intensité ne suffit pas, la phase compte.* <i>d</i><sub>2</sub> est un coefficient pair et ne voit pas l'orientation ; les coefficients impairs (la « phase », qui change de signe dans le miroir) séparent toutes les solutions accidentelles des vraies coïncidences (**calculé**). Exiger les deux à la fois est bien plus fort que <i>d</i><sub>2</sub> = 0 seul, et les jumelles sont chirales (**piste à explorer**).
6. *Un résultat qui dépasse les jumelles.* Le théorème de parité est un test en une addition : si la somme du mot est paire, il n'y a aucune coïncidence (**Lean**). Il exclut presque la moitié des classes, et c'est sans doute le résultat le plus directement utilisable de cette partie.

**Les formes modulaires n'en disent pas plus** ([agent MF](research/11-parallel-agents/README.md#agent-mf-eisenstein-or-cusp-forms-purely-eisenstein)). Sous le sous-groupe d'indice 336 qui conserve l'admissibilité (un conjugué du sous-groupe de congruence de niveau 196), <i>d</i><sub>2</sub> varie par un cocycle de poids 4 dont la classe est purement d'Eisenstein : valeurs propres de Hecke 1 + <i>p</i><sup>3</sup> pour <i>p</i> = 3,5,11, aucune partie parabolique (**calculé**). Cette classe est la même pour les jumelles et pour des classes fertiles, elle ne peut donc pas les séparer. Elle ramène quand même la question à une seule orbite, celle de <i>f</i><sub>1</sub> = (−5,17), et à une seule équation de cocycle (**preuve écrite**). [L'agent MU](research/11-parallel-agents/README.md#agent-mu-the-lead-of-murakami-eichler-integrals-a-clean-formula-but-no-bound) écrit <i>d</i><sub>2</sub> comme la limite radiale d'une intégrale d'Eichler de poids 4, une forme modulaire quantique (**calculé numériquement**) ; mais la même forme vaut pour des classes fertiles, qui ont bien des zéros, donc cela seul ne donne aucune borne.

**En images.** Le premier schéma est exact : les fractions colorées selon la parité, et l'axe de <i>E</i> entre ses deux points fixes, racines de 259<i>x</i><sup>2</sup> − 183<i>x</i> − 116 = 0, soit environ −0,403 et 1,110. Le deuxième est schématique : il montre la forme de la surface <i>X</i><sub>0</sub>(28) (genre 2, 6 pointes) et la boucle fermée que dessine l'axe, mais pas son tracé réel. Le troisième résume l'état des jumelles.

<p align="center"><img src="figures/twins_farey_fr.svg" alt="Le pavage de Farey entre -0,7 et 1,4, avec les fractions colorées selon la parité (impair/impair, impair/pair, pair/impair). Un grand arc doré, l'axe de E, va de -0,403 à 1,110. E modulo 2 garde les trois couleurs." width="860"></p>

<p align="center"><img src="figures/twins_surface_fr.svg" alt="Une surface à deux trous (genre 2) avec six pointes. Une boucle dorée en pointillés passe autour des deux trous : c'est l'axe de E refermé, de longueur environ 13,3. Le tracé est schématique." width="860"></p>

<p align="center"><img src="figures/twins_status_fr.svg" alt="Tableau de l'état des jumelles. Lean : si n n'est pas congru à plus ou moins 2 modulo 7, aucune coïncidence ; zéro double et miroir. Calculé : aucune coïncidence jusqu'à 10 puissance 11 ; |d2| au moins 1680 jusqu'au dénominateur 1000. Preuve écrite : pas d'autre symétrie. Ouvert : n congru à plus ou moins 2 modulo 7 et n au-delà de 10 puissance 11." width="860"></p>

**Ce que nous ferions ensuite.** Rédiger une note courte avec le théorème de parité, la réduction à <i>d</i><sub>2</sub>, la loi modulo 7, la recherche jusqu'à 10<sup>11</sup> et la question ouverte posée avec la stratégie des formes, et la soumettre à des spécialistes des sommes de Dedekind, des <i>q</i>-rationnels ou des nœuds.
