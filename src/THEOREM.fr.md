# Le théorème du cœur d'or : énoncé et preuve

*[English version](THEOREM.md)* · *Olivier Cedrati et Claude (Anthropic), 28 décembre 2026.*

**Statut :** le théorème du §2, le cas doré (§4), le critère (§6), la congruence (§7) et le théorème du §8 sont **vérifiés par Lean** ([fichiers](lean/README.md)). Ce qui est seulement calculé ou conjecturé est signalé. Relu par des IA seulement.

## 1. Le cadre

**La représentation.** On pose $\delta=u-u^{-1}$ et $N_6=\delta^2+1$. Soient $S,T$ les générateurs habituels de $\mathrm{SL}_2(\mathbb Z)$ et
```math
\rho(S)=\begin{pmatrix}0&-1\cr 1&0\end{pmatrix},\quad \rho(T)=\begin{pmatrix}u&1\cr 0&u^{-1}\end{pmatrix}
```
et les deux vecteurs
```math
e_1=\begin{pmatrix}1\cr 0\end{pmatrix},\quad w=\begin{pmatrix}1\cr -\delta\end{pmatrix}
```
À une normalisation près, c'est la représentation de Burau réduite du groupe de tresses à trois brins, et le groupe modulaire $q$-déformé de Morier-Genoud et Ovsienko, avec $q=u^2$.

**Les deux polynômes.** Pour $\gamma$ dans $\mathrm{SL}_2(\mathbb Z)$ :
- $\Sigma(\gamma)$ est le coefficient en bas à gauche de $\rho(\gamma)$. Si la première colonne de $\gamma$ est $(b,s)$, c'est le **dénominateur quantique** de $b/s$, à une puissance de $u$ près.
- $J(\gamma)$ est la seconde coordonnée de $\rho(\gamma)w$. Si la première colonne de $\gamma$ est $(a,s)$, c'est le **polynôme de Jones** du nœud rationnel $s/(-a)$, à une unité et un changement de variable près (Lawrence et Rosenstein, théorème 4.2).

**Notations.** On utilise $L=ST^{-1}S^{-1}$ et une matrice $K_0$ :
```math
L=\begin{pmatrix}1&0\cr 1&1\end{pmatrix},\quad K_0=\begin{pmatrix}\delta&1\cr 1&-\delta\end{pmatrix}
```
Pour une matrice $g$, $\tilde g$ est $g$ dont on a échangé les deux lignes et les deux colonnes. Donc $\tilde T=L$.

## 2. Le théorème

On fixe un entier $p$. On pose $R=TL^{-p}$ et
```math
P=L^p\thinspace T\thinspace L^{-p},\quad P'=R\thinspace T\thinspace R^{-1}
```
Ce sont deux copies de $T$, centrées en $1/p$ et en $(p-1)/p$.

**Paires permises.** Ce sont les paires $(g,g')$ obtenues à partir des deux paires de départ
- $(1,1)$ (premier type),
- $(L^p,\ R)$ (second type),

par trois mouvements :
```math
\begin{aligned}
(g,\ g')&\to(T^{\pm1}g,\ T^{\pm1}g')\cr
(g,\ g')&\to(P^{\pm1}g,\ P'^{\pm1}g')\cr
(g,\ g')&\to(g\thinspace T^n,\ g'\thinspace T^n)
\end{aligned}
```

> **Théorème.** Pour toute paire permise $(g,g')$, on pose
> 
> ```math
> \begin{aligned}
> A&=g'^{-1}\thinspace S^{-1}\cdot L^{p-1}T\cdot\tilde g\thinspace ST\cr
> B&=g'^{-1}\thinspace S^{-1}\cdot T^{p+1}\cdot g
> \end{aligned}
> ```
> 
> Alors $J(A)=u^{-1}\thinspace\Sigma(B)$. Plus précisément,
> 
> ```math
> \rho(A)\thinspace w=\lambda\thinspace e_1+u^{-1}\thinspace\rho(B)\thinspace e_1
> ```
> 
> où le reste est $\lambda=J(L^p)$ pour le premier type et $\lambda=u^{-1}J(L^{-p})$ pour le second.

**En mots.** Les blocs du milieu, $L^{p-1}T$ et $T^{p+1}$, sont le **cœur** : ils donnent le motif
```math
[x+p-1,\ 1,\ x]\quad\longleftrightarrow\quad[x,\ x+p+1]
```
où $x$ est absorbé par les mouvements avec $T$. Les matrices $g$ et $g'$ sont les deux **bords**. Le reste $J(L^p)$ est, à une unité et au miroir près, le polynôme de Jones de l'entrelacs torique $T(2,p)$. Pour lire $A$ et $B$ comme un nœud et une fraction, on les multiplie par des puissances de $T$ de façon que les coefficients en bas à droite soient entre $0$ et $s$ ; cela change seulement les deux côtés par la même puissance de $u$.

## 3. La preuve

**Étape 1. Une torsion.** Pour tout $g$, $\rho(\tilde g)K_0=K_0\thinspace\rho(g)$. Il suffit de le vérifier sur $S$ et $T$. De plus, $\rho(ST)w=u^{-1}K_0e_1$.

**Étape 2. La matrice $\Lambda$.** On pose $X=u^p$ et
```math
\Lambda=\rho(S)^{-1}\bigl(\rho(L^{p-1}T)K_0-\rho(T^{p+1})\bigr).
```
Un calcul direct donne une matrice triangulaire supérieure :
```math
\Lambda=\begin{pmatrix}u\thinspace\alpha&\kappa\cr 0&u^{-1}\beta\end{pmatrix}
```
avec
```math
\begin{aligned}
\alpha&=\frac{X-N_6X^{-1}}{\delta}\cr
\beta&=\frac{N_6X-X^{-1}}{\delta}\cr
\kappa&=\frac{Xu^{-2}-X^{-1}u^{2}}{\delta}
\end{aligned}
```
En $u=1$, elle devient une translation (pour $p\ne0$) :
```math
\Lambda=\begin{pmatrix}p&p-2\cr 0&p\end{pmatrix},\quad z\mapsto z+\frac{p-2}{p}
```

**Étape 3. L'assemblage.** Pour **tous** $g$ et $g'$, les étapes 1 et 2 donnent
```math
\rho(A)w-u^{-1}\rho(B)e_1=u^{-1}\rho(g')^{-1}\thinspace\Lambda\thinspace\rho(g)e_1.
```
Le théorème est donc vrai dès que $\Lambda\rho(g)e_1=c\thinspace\rho(g')e_1$ pour un scalaire $c$, et alors $\lambda=u^{-1}c$.

**Étape 4. Les paires permises vérifient cette condition.**
- *Départ.* $\Lambda e_1$ est un multiple de $e_1$, et $\Lambda\rho(L^p)e_1$ est un multiple de $\rho(R)e_1$.
- *Mouvements.* $\Lambda\rho(T)=\rho(T)\Lambda$ et $\Lambda\rho(P)=\rho(P')\Lambda$. La condition est donc conservée quand on multiplie $g$ et $g'$ à gauche par $T$ et $T$, ou par $P$ et $P'$. Multiplier à droite par $T^n$ multiplie seulement $\rho(g)e_1$ et $\rho(g')e_1$ par la même puissance de $u$. ∎

**Ce qu'est $\Lambda$.** Un **entrelaceur** : la représentation $\rho$, restreinte au groupe engendré par $T$ et $P$, et restreinte au groupe engendré par $T$ et $P'$, est la même au changement de base $\Lambda$ près. Les deux groupes se déduisent l'un de l'autre par une translation de $(p-2)/p$, qui n'est pas dans $\mathrm{SL}_2(\mathbb Z)$ pour $p\ge3$.

## 4. Le cas doré, $p=1$

Pour $p=1$, $\Lambda=\rho(T^{-1})$. Donc la paire $(g,T^{-1}g)$ vérifie la condition de l'étape 3 pour **tout** $g$, et pas seulement pour les paires permises du §2, et le reste est une puissance de $u$ : le nœud trivial.

> **Théorème (cas doré).** Soit $a(a+1)-bs=1$. Il existe un $g$ tel que, avec $p=1$ et $g'=T^{-1}g$, on ait
> 
> ```math
> A\thinspace T^{-1}=\begin{pmatrix}a&b\cr s&a+1\end{pmatrix}
> ```

De plus, la première colonne de $B$ est $(a-1,s)$ : la fraction est $(a-1)/s$.

La condition $a(a+1)\equiv1 \pmod s$ est l'équation de $1/\varphi$, l'inverse du nombre d'or. Le [théorème doré](https://github.com/cedrati/jones-rational-coincidences/blob/main/golden/README.fr.md) est donc le cas $p=1$, sans rien oublier.

*Preuve.* Avec la réflexion $\bar g$ (la conjugaison par $`\mathrm{diag}(1,-1)`$), on a $\tilde g=S\bar gS^{-1}$. Cela donne $AT^{-1}=g^{-1}(TS^{-1}TS)\bar g$. La matrice $TS^{-1}TS$ est $kU\bar k^{-1}$ avec $U=ST$ et $k=T^{-1}S$, donc $AT^{-1}=hU\bar h^{-1}$ avec $h=g^{-1}k$. Toute matrice comme dans l'énoncé, de déterminant 1, a cette forme : c'est un fait classique (nombre de classes un pour $\mathbb Z[\varphi]$, avec une unité de norme $-1$), prouvé en Lean par une descente d'Euclide. ∎

## 5. La règle sur les fractions continues

Nous avons d'abord trouvé les bords permis dans une table. Pour $p\ge3$, les deux bords ont le numérateur $N=pM$. Le bord droit est $N/(M+e)$. Le bord gauche, lu dans l'autre sens, est $N/l$ avec $N-l=M-e$. Les deux fractions doivent être réduites.

> **Règle.** La coïncidence a lieu, pour tout $x$, exactement quand $M/e$ est dans l'orbite de $1/0$ sous le groupe $G_p$ engendré par $S$ et $T^p$ ; autrement dit, quand $M/e$ a une fraction continue signée dont toutes les entrées sont des multiples de $p$.

- **C'est la même condition qu'au §2** (**prouvé** sur papier). Le changement de coordonnée $z\mapsto pz-1$ envoie $T$ sur $T^p$ et $P$ sur $L^{-p}$. Le groupe engendré par $T^p$ et $L^p$ est d'indice 2 dans $G_p$, au signe près, et $S$ échange les deux générateurs, au signe près. Les deux orbites du §2, celles de $\infty$ et de $1/p$, forment donc ensemble l'orbite de $\infty$ sous $G_p$. La relation entre les deux bords, $l=M+e+(p-2)M$, est l'action de $\Lambda$ en $u=1$.
- **La lecture des bords comme $g$ et $g'$** est **calculée**, pas rédigée comme une preuve. Pour $3\le p\le7$, la règle a été testée sur 27 737 paires de bords : 855 coïncidences, 26 882 échecs, aucune exception (trois valeurs de $x$, modulo un grand nombre premier). Sur un échantillon, 700 égalités ont été vérifiées exactement.
- **Qu'il n'y ait pas d'autres bords** est **conjecturé**. Calculé pour tous les dénominateurs jusqu'à 3 000, pour $3\le p\le12$.

## 6. Quand une telle matrice existe-t-elle ?

Soient $c=g\cdot\infty$ et $c'=g'\cdot\infty$ deux fractions, et $P_c=gTg^{-1}$. On note $\Sigma(c)$ et $J(c)$ les deux polynômes de $g$, et $\bar J$ le polynôme $J$ où l'on échange $u$ et $u^{-1}$ (l'image miroir).

> **Critère.** Il existe une matrice inversible qui commute à $\rho(T)$ et transporte $\rho(P_c)$ sur $\rho(P_{c'})$ si et seulement si
> 
> ```math
> J(c)\thinspace\bar J(c)=J(c')\thinspace\bar J(c')
> ```
> 
> Dans la base $(e_1,w)$ de vecteurs propres de $\rho(T)$, c'est alors, à un facteur près,
> 
> ```math
> \Lambda=\begin{pmatrix}\bar J(c')\thinspace\Sigma(c)&0\cr 0&\bar J(c)\thinspace\Sigma(c')\end{pmatrix}
> ```

*Preuve.* Une matrice commute à $\rho(T)$ exactement quand elle est diagonale dans cette base. La trace de $\rho(T)\rho(P_c)$ vaut $2-J(c)\bar J(c)$, donc la condition est nécessaire. Pour la matrice ci-dessus, $\Lambda\rho(P_c)-\rho(P_{c'})\Lambda$ vaut $J(c)\bar J(c)-J(c')\bar J(c')$ fois une matrice de rang un, donc la condition est suffisante. La matrice est inversible, sur les fractions rationnelles en $u$, parce que $J$, $\bar J$ et $\Sigma$ ne sont pas nuls : en $u=1$, ils valent le dénominateur, au signe près. ∎

**Ce critère est proche de résultats connus.** Pour les nœuds à deux ponts, $J\bar J$ détermine le polynôme $Q$, et réciproquement (Kanenobu, 1989) ; la condition dit donc « même polynôme $Q$ ». Voir [PRIOR-WORK.md](PRIOR-WORK.md).

**Une matrice ne suffit pas.** Pour obtenir des coïncidences, il faut aussi un point de départ, comme le cœur du §2. L'existence de $\Lambda$ seule n'en donne aucune.

## 7. Une condition nécessaire pour toute coïncidence

> **Théorème.** Soit $s\ne0$. Si $J(\gamma)=\pm u^k\thinspace\Sigma(\gamma')$, où les premières colonnes de $\gamma$ et $\gamma'$ sont $(a,s)$ et $(b,s)$, alors $s$ divise $(a-b)ab+a+b$. Autrement dit,
> 
> ```math
> a+a^\ast\equiv b-b^\ast \pmod s
> ```
> 
> où l'étoile est l'inverse modulo $s$.

Le côté gauche est la trace de $\gamma$. Chaque polynôme porte un tel nombre dans sa pente en $u=1$. Le même argument donne $a+a^\ast\equiv c+c^\ast$ pour deux nœuds, et $b-b^\ast\equiv d-d^\ast$ pour deux fractions. La condition n'est pas suffisante.

## 8. Toute coïncidence est le début d'une famille infinie

C'était une conjecture, énoncée après les recherches du §9. C'est maintenant un théorème, **vérifié par Lean** (`Germination.lean`).

> **Théorème (germination).** Soient $A$ et $B$ deux matrices entières de déterminant 1 telles que
> 
> ```math
> J(A)=u^{-1}\thinspace\Sigma(B),
> ```
> 
> de premières colonnes $(a,s)$ et $(b,s)$, avec $|s|>2$. Alors $(A,B)$ est le premier terme d'une famille infinie de coïncidences, avec une infinité de dénominateurs. La famille est portée par une matrice $X$ qui commute avec $\rho(T)$. En $u=1$, $X$ est la translation de $t/m$, où $m=a-b\ne0$ et $t$ est un entier.

Si les deux polynômes ne sont égaux qu'à une unité $\pm u^k$ près, on remplace $B$ par $\pm T^jB$ pour un $j$ convenable : la fraction ne change que d'un entier.

*Preuve.* Posons $g_1=A(ST)^{-1}$, $g_2=B$ et $X=\rho(g_1)K_0-\rho(g_2)$.

**Étape 1. Une coïncidence est un zéro.** D'après l'étape 1 du §3, le coin inférieur gauche de $X$ est $uJ(A)-\Sigma(B)$. Il est donc nul.

**Étape 2. Le miroir donne le reste.** Notons par une barre l'échange de $u$ et $u^{-1}$, et posons
```math
F=\begin{pmatrix}1&-\delta\cr\delta&1\end{pmatrix}.
```
Pour toute matrice $g$,
```math
\overline{\rho(g)}\thinspace F=F\rho(g),\qquad \overline{K_0}\thinspace F=FK_0,\qquad\text{donc}\quad\overline{X}\thinspace F=FX.
```
L'égalité $X_{21}=0$ est une égalité de polynômes, donc elle reste vraie quand on échange $u$ et $u^{-1}$ : on a aussi $\bar X_{21}=0$. La deuxième ligne de la dernière égalité donne alors $\bar X_{22}=X_{11}$ et $\bar X_{22}=\delta X_{12}+X_{22}$. Donc $X_{11}-X_{22}=\delta X_{12}$, ce qui dit exactement que $X$ commute avec $\rho(T)$.

**Étape 3. Le point de germination.** Posons $h=g_2^{-1}g_1$ et
```math
P=h\thinspace\tilde T\thinspace h^{-1},\qquad Q=g_1\thinspace\widetilde{(g_2^{-1}Tg_2)}\thinspace g_1^{-1}.
```
Soient $Y=\rho(g_1)K_0$ et $G=\rho(g_2)$, donc $X=Y-G$. Alors $XG^{-1}Y=YG^{-1}X$, car les deux valent $YG^{-1}Y-Y$. La règle $\rho(\tilde g)K_0=K_0\rho(g)$ donne $\rho(P)G^{-1}Y=G^{-1}Y\rho(T)$ et $\rho(Q)Y=YG^{-1}\rho(T)G$. Avec $X\rho(T)=\rho(T)X$, on obtient
```math
X\rho(P)\thinspace G^{-1}Y=XG^{-1}Y\rho(T),\qquad \rho(Q)X\thinspace G^{-1}Y=YG^{-1}X\rho(T)
```
Les deux membres de droite sont égaux. La matrice $G^{-1}Y$ est inversible, car $\mathrm{det}\thinspace K_0=-(\delta^2+1)$ n'est pas nul. Donc $X\rho(P)=\rho(Q)X$.

**Étape 4. La famille.** D'après l'étape 3 du §3, les matrices
```math
A_n=Q^{-n}\thinspace g_1\thinspace\widetilde{P^n}\thinspace ST,\qquad B_n=Q^{-n}\thinspace g_2\thinspace P^n
```
vérifient $J(A_n)=u^{-1}\Sigma(B_n)$ pour tout $n$.

**Étape 5. Elle ne s'arrête pas.** Le dénominateur de $A_n$ et de $B_n$ est $s+n\alpha-n^2m^2s^3$, pour un entier $\alpha$. Le coefficient de $n^2$ n'est pas nul : si $m=0$, les déterminants obligent $s$ à diviser 2. ∎

**Des nœuds, pas seulement des dénominateurs** (**vérifié par Lean**, `Knots.lean`). Un dénominateur pair donne un entrelacs à deux composantes. Si $s$ est impair, les termes de rang pair gardent un dénominateur impair, $s+2n\alpha-4n^2m^2s^3$, et prennent une infinité de valeurs. Comme $|s|$ est le déterminant du nœud rationnel $s/(-a)$ (un invariant classique), la famille contient une infinité de nœuds rationnels distincts, et une infinité de fractions distinctes.

**Exemple.** La coïncidence $5/(-2)$ avec $1/5$ donne $95/(-53)$ avec $54/95$, puis $445/(-258)$ avec $259/445$, et ainsi de suite. La coïncidence $19/(-7)$ avec $4/19$ donne les dénominateurs $19$, $51965$, $227411$...

**Le point de germination est explicite.** $P$ fixe la fraction $h\cdot0$, dont le dénominateur est exactement $|m|\thinspace s$. Une recherche avait trouvé, pour 767 coïncidences, un point dont le dénominateur était lié à $s$ et au pas. Pour 755 d'entre elles, le dénominateur trouvé est $|m|\thinspace s$ (**calculé**). Les 12 autres en ont un plus petit.

**Ce que le théorème ne dit pas.** Il part d'une coïncidence, et ne dit pas d'où viennent les premières. Il ne dit pas que la famille contient toutes les coïncidences qui ont la même matrice $X$.

## 9. Autres cœurs, et questions ouvertes

**Le cœur général** (**vérifié par Lean**, `seed_laurent`). Les étapes 3 et 4 marchent pour deux blocs du milieu quelconques. Chaque paire de blocs donne donc sa propre matrice $\Lambda$, et ses propres familles quand cette matrice est un entrelaceur.

**Un second cœur, avec la même $\Lambda$** (**vérifié par Lean**, `six_laurent`). Une autre paire de blocs donne exactement $(u^2+u^{-2})\Lambda$, où $\Lambda$ est la matrice de $p=3$. Il a donc les mêmes paires permises, et son reste est multiplié par $u^2+u^{-2}$, le polynôme de l'entrelacs de Hopf.

**Sept autres cœurs sont connus** (le premier est celui ci-dessus ; les familles des six autres sont maintenant **vérifiées par Lean** aussi, `NewHearts.lean`). En dessous de 30 000, pour $a-b=p$ entre 3 et 9, il y a 741 coïncidences. Le théorème en donne 516, et ces cœurs donnent les 225 autres :

| Pas, à un entier près | Nombre de cas | Reste |
| --- | --- | --- |
| 1/3, le second cœur | 71 | le produit des polynômes de $T(2,2)$ et de $T(2,3)$ |
| 2/3 | 10 | pas un entrelacs torique |
| 1/2 | 8 | pas un entrelacs torique |
| 6/7 | 97 | le polynôme du nœud rationnel $7/2$ |
| 3/4 | 16 | pas un nœud rationnel |
| 8/9 | 20 | pas un nœud rationnel |
| 5/9 | 3 | pas un nœud rationnel |

**Les quatre derniers ont été trouvés en dernier.** Un exemple est le nœud $89/(-27)$ avec la fraction $20/89$ ; il vient de la paire $19/(-11)$ et $4/19$. Pour chacun de ces cœurs, le groupe engendré par $T$ et quelques copies entrelacées de $T$, appliqué à un petit nombre de points de départ, redonne tous les cas (**calculé**).

**Avant le théorème du §8**, le même énoncé a été vérifié cas par cas (**vérifié par Lean**, `EveryFamily.lean`). Prenons une coïncidence, avec ses deux matrices $g_1$, $g_2$ et $X=\rho(g_1)K_0-\rho(g_2)$. Si deux matrices entières $p$, $q$ vérifient $X\rho(p)=\rho(q)X$, alors les paires $(p^n,q^n)$ donnent une coïncidence pour chaque $n$. Un petit programme vérifie cette égalité avec des polynômes exacts, et Lean prouve que ce programme est correct (`family_of_good`). Il a été appliqué à deux listes :

| Liste | Coïncidences | Ce que Lean prouve pour chacune |
| --- | --- | --- |
| $s$ sous 3 000, une par polynôme | 767 | c'est le premier terme d'une famille infinie, aux dénominateurs croissants |
| $s$ sous 30 000 et $a-b$ entre 3 et 9 | 741 | la même chose |

Lean ne dit pas que ces listes sont complètes. Cela vient des recherches (**calculé**).

**Deux conditions sur les premières graines** (**vérifié par Lean**, `Palindrome.lean` et `Seeds.lean`). Posons $h=g_2^{-1}g_1$, comme au §8, et $M=\rho(h)K_0-I$. Les deux ne dépendent que de $h$, l'« ADN » de la coïncidence. Si $(A,B)$ est une coïncidence, il existe des polynômes de Laurent $x$ et $y$, avec $x(1)=a-b$, tels que

*le polynôme est une moitié multipliée par son miroir :*
```math
-\delta^2-\mathrm{tr}\bigl(\rho(h)K_0\bigr)=\bar x\thinspace x
```

*et l'idéal engendré par les coefficients de $M$ est engendré par $\bar x$, $y$ et $x$ :*
```math
\bigl(M_{11},M_{12},M_{21},M_{22}\bigr)=\bigl(\bar x,\ y,\ x\bigr),\qquad \delta\thinspace y=\bar x-x
```

Le membre de gauche de la première égalité est toujours un palindrome ; la condition dit qu'il se sépare en une moitié et son image dans le miroir. *Preuve.* $\rho(g_2)M=X$, qui est triangulaire de diagonale $(\bar x,x)$ d'après le §8. La première condition est $\mathrm{det}\thinspace X$. Pour la seconde, $\rho(g_2)$ est inversible, donc $M$ et $X$ ont le même idéal de coefficients. ∎

La matrice $hW$ a pour déterminant $-1$ et pour trace $-(a-b)^2$ ; pour chaque écart $a-b$, il n'y a donc qu'un nombre fini de classes. Ce que donnent les deux conditions (elles sont **vérifiées par Lean** ; savoir si une classe les remplit est **calculé**) :

| $a-b$ | Classes | Échouent à une condition | Passent les deux | Passent les deux et donnent des coïncidences |
| --- | --- | --- | --- | --- |
| 1 à 26 | 665 | 563 : exclues | 102 | 102 |
| 27 à 34, prédit avant la recherche | 644 | 578 : exclues | 66 | 64 trouvées ; 2 pas trouvées jusqu'à 100 000 |

Pour $a-b$ de 1 à 26, les deux conditions donnent exactement les classes qui ont des coïncidences. Pour 27 à 34, les prédictions ont été écrites avant la recherche, et 64 des 66 ont été confirmées ; les deux autres sont les classes $(1,9,11,2,2)$ et $(1,2,2,11,9)$ de l'écart 28, qui ressemblent aux classes confirmées. Pour chacune des 166 classes qui donnent des coïncidences, une coïncidence est vérifiée avec des polynômes de Laurent exacts ([liste](research/10-first-seeds/coincidences.tsv) ; **calculé**, pas Lean), et le plus petit point de départ trouvé a un dénominateur d'au plus 13 fois $a-b$. Pour les deux classes de l'écart 28, il n'y en a aucun jusqu'à 100 000, soit environ 3 600 fois $a-b$ (pour $(1,9,11,2,2)$ : 1,56 milliard de candidates dans les cinq rotations du mot, chaque fois avec $|c|\le3$ ; pour le miroir $(1,2,2,11,9)$ : de même, aussi jusqu'à 100 000). Ces deux classes sont le miroir l'une de l'autre (le mot lu à l'envers), et dans la table une classe et son miroir ont toujours le même statut (une observation, pas un théorème). Leur moitié est un polynôme irréductible de degré 13, et pour les cinq rotations du mot, la fraction imposée échoue exactement (un polynôme non nul ; **calculé** avec des polynômes exacts, et retrouvé indépendamment par ChatGPT). Nous avions d'abord conjecturé que les deux conditions sont aussi suffisantes, mais ces deux classes rendent cela douteux : il manque peut-être une troisième condition. Les 21 classes que la première condition laissait ouvertes échouent toutes à la seconde.

**Pourquoi une classe est exclue.** Le plus souvent, la raison est élémentaire (**vérifié par Lean** sous forme générale, `Sterile.lean`). Pour $u$ sur le cercle unité, $\mathrm{det}\thinspace M=|x|^2$, donc il ne peut pas être négatif : cela exclut 1 095 des 1 141 classes. Dans un corps fini où $u^{-1}$ est le conjugué de $u$, si $\mathrm{det}\thinspace M=0$, alors $x$, $\bar x$ et $y$ s'annulent ensemble, donc $M=0$ : cela en exclut 8 de plus, et 22 autres avec le même argument sur $u^2$ (cette variante est seulement écrite ici, pas dans Lean). Les 16 autres demandent la comparaison des idéaux. La raison pour chaque classe est dans une [table en texte simple](research/10-first-seeds/classes.tsv).

**La forme exacte de la question** (**vérifié par Lean**, `Converse.lean`). Notons $v_c=\rho(g)e_1$ le vecteur quantique de la fraction $c=g\cdot\infty$. Alors :
```math
h\ \text{est l'ADN d'une coïncidence}\iff M e_1=z\thinspace v_c\ \text{pour une fraction }c\text{ et un polynôme de Laurent }z
```

La coïncidence est alors $g_2=g^{-1}$, $g_1=g^{-1}h$, et $z=\bar x$. Deux faits le permettent : une coïncidence est exactement un coin nul ($J(g_1ST)-u^{-1}\Sigma(g_2)=u^{-1}X_{21}$), et $\rho$ ne dépend que de la matrice entière (`Presentation.lean`). Changer $h$ dans sa classe conjugue $M$ par un $\rho(g)$. Donc **une classe donne des coïncidences si et seulement si $Mv_c$ est un multiple de $v_{c'}$ pour deux fractions $c$ et $c'$**. En $u=1$, $c'$ est fixé par $c$ ; c'est exactement ce que testent les recherches, une fraction $c$ à la fois. Ce qui manque pour la suffisance, c'est une raison pour laquelle une telle fraction existe quand les deux conditions sont remplies.

Les tests en des points n'ajoutent rien : aux racines de l'unité d'ordre $2n$ pour $n\le5$, et exactement dans les corps finis $\mathbb F_l$ pour $l\le71$. Trois tests globaux ne séparent rien non plus : le groupe des classes du corps de la moitié $x$ (trivial chaque fois qu’il est défini, pour les 168 classes qui passent les deux conditions), et les valeurs réelles de $u^2$, positives ou négatives. Ils n'excluent même pas les 16 classes que seuls les idéaux excluent ; une obstruction pour les deux classes ouvertes, s'il y en a une, doit donc être du même genre, globale. Une observation de plus (**calculé**) : 9 des 16 classes exclues par les idéaux ont un point, modulo un nombre premier, où la moitié $x$ rencontre son miroir $\bar x$ hors du centre $u=\pm1$ ; là, $\delta\ne0$, et le miroir force $M$ à s'annuler, ce qu'elle ne fait pas. Les 7 autres (écarts 18, 22, 30, 34) sont différentes : aux points où $x$ rencontre $\bar x$, $M$ s'annule bien, et les idéaux diffèrent d'une façon qu'aucun point isolé ne montre. Les deux classes ouvertes ne rencontrent leur miroir qu'au centre, où $\delta=0$ et où le miroir ne dit rien. Si elles sont stériles, la raison est donc soit au centre, soit de ce second genre, global. Un test au centre (un développement autour de $u=1$ modulo 7, 49 ou une puissance de 2) exclut toutes les classes stériles essayées pour lesquelles 7 divise $a-b$, sauf celles qu'excluent les idéaux, et aucune classe qui donne des coïncidences ; les deux classes ouvertes le passent, modulo 7 jusqu'à l'ordre 4, modulo 49 jusqu'à l'ordre 3, modulo 343 à l'ordre 2, et modulo 16 et 32 à l'ordre 3 (**calculé**). Les programmes sont dans [research/10-first-seeds](research/10-first-seeds/).

**Une cible précise** (six agents, [research/11-parallel-agents](research/11-parallel-agents/README.md)). Pour un $c$ admissible, le déterminant croisé $D_c(u)=\mathrm{det}(Mv_c,v_{c'})$ s'annule toujours à l'ordre 2 en $u=1$ ; le coefficient suivant est un entier $d_2(c)$, une somme de type Dedekind–Rademacher, et une coïncidence force $d_2(c)=0$. Pour la classe ouverte, $d_2(c)\ne0$ pour les 43 578 valeurs admissibles de $c$ jusqu'au dénominateur 1 000 (**calculé**). Ses valeurs sont toutes des multiples de 240, et leur plus petite valeur absolue est 1 680, atteinte à répétition. Il suffirait donc de prouver que $d_2(c)$ ne s'annule jamais, par exemple que $|d_2(c)|\ge1680$. C'est une question diophantienne précise, encore ouverte.

**Le miroir de $E$** (**vérifié par Lean**, `Mirror.lean`, théorème `mirror_D`). Le point $E\cdot c$ est la fraction du mot $h\tilde g S$, car $\tilde g=WgW$. Pour tous les mots $h,g,g'$ et tout $u$ avec $1+\delta^2\ne0$,
$$\mathrm{det}\bigl(Mv_{h\tilde gS},\,v_{h\tilde g'S}\bigr)(u)=-\,\mathrm{det}\bigl(Mv_g,\,v_{g'}\bigr)(u^{-1}).$$
Remplacer le couple $(c,c')$ par $(E\cdot c,E\cdot c')$ renverse donc le polynôme $D_c$ (miroir $u\leftrightarrow u^{-1}$), au signe et à la puissance de $u$ près, qui viennent du choix des mots. La preuve n'utilise que le miroir $F$ du théorème de germination, la relation de jumelage $\rho(\tilde g)K_0=K_0\rho(g)$ et le fait que $M$ commute avec $\rho(h)K_0$. Le zéro double en $u=1$ est sa propre image dans le miroir, donc $|d_2(E\cdot c)|=|d_2(c)|$ (**vérifié par Lean**, `mirror_DL` et `mirror_d2` : dans $\mathbb Z[u,u^{-1}]$, si $D_c=(u-1)^2Q$ avec $d_2(c)=Q(1)$, alors $D_{E\cdot c}=(u-1)^2Q'$ avec $Q'(1)=-Q(1)$ ; le facteur $Q$ est unique, `factor_unique` ; que $D_c$ s'annule bien à l'ordre 2, donc que la factorisation existe, est maintenant aussi **vérifié par Lean**, `DoubleZero.lean`). La question se ramène donc aux orbites de $E$ ; les 11 valeurs de $c$ avec $|d_2|=1680$ sous 1 000 se répartissent en 9 orbites différentes (**calculé**), et il n'y a pas d'autre symétrie : les matrices qui commutent avec $E$ sont les $\pm E^k$ (**preuve écrite**).

**Une loi parabolique** ([research/11-parallel-agents/V](research/11-parallel-agents/V/PARABOLIC.md)). Soit $c_0$ admissible, $P$ la matrice parabolique qui le fixe et $t=\mathrm{det}(f,f_0)$. Alors $d_2(P^kc)=d_2(c)+d_2(c_0)\,k^2t^2+k\,s(c,c_0)$ pour tout $k$, avec $s$ indépendant de $k$. Une identité exacte entre polynômes est **vérifiée par Lean** (`parabolic_D`) ; le développement en $u=1$ est une **preuve écrite**. La loi a été trouvée par le calcul par un agent, avec deux faits seulement **calculés** : si $d_2(c_0)=0$, alors $P$ est une symétrie exacte, comme dans toutes les classes fertiles testées ; pour la classe ouverte, on ne connaît pas de seconde symétrie de ce genre.

**Rationnels quantiques et espaces lenticulaires** ([research/11-parallel-agents](research/11-parallel-agents/README.md)). Nos vecteurs quantiques sont les $q$-rationnels de Morier-Genoud et Ovsienko : $\rho(g)e_1$ donne $[g\cdot\infty]_q$ avec $q=u^2$ (**vérifié par Lean**, `QRational.lean`). Le point $u=1$ est $t=-1$ pour le polynôme de Jones, le point du déterminant. Avec $n$ le déterminant commun des deux nœuds associés à $c$, et $S_{22}(a,n)$ la somme sur $j$ mod $n$ de $\bar B_2(j/n)\bar B_2(aj/n)$, on a $d_2=\pm\bigl[30n^2\bigl(S_{22}(b,n)-S_{22}(a,n)\bigr)-2n+2/n\bigr]$ (**preuve écrite**, vérifiée exactement sur des milliers de valeurs). Par une somme de cosécantes, cela compare les torsions de Reidemeister des deux espaces lenticulaires $L(n,a)$ et $L(n,b)$, les revêtements doubles ramifiés (**calculé**). Mais l'équation seule a des solutions accidentelles qui ne sont pas des coïncidences, la première pour $n=601$ (**calculé**) : une preuve de $d_2\ne0$ doit utiliser la classe elle-même, pas seulement la taille ou l'arithmétique de ces sommes.

**La loi modulo 7** (**vérifié par Lean**, `L7Mod7.lean`). Pour la classe ouverte $(1,9,11,2,2)$, $d_2\,n\equiv2-4n^2 \pmod 7$, où $n$ est le déterminant commun des deux nœuds ; donc $d_2\ne0$ sauf si $n\equiv\pm2 \pmod 7$. Une coïncidence ne pourrait apparaître que dans cette classe de restes, et $|d_2|=1680=240\cdot7$ y est la plus petite valeur non nulle.

**Parité** ([research/11-parallel-agents/E2](research/11-parallel-agents/E2/REPORT.md)). Si la somme du mot est paire ($E$ mod 2 est une involution), alors $d_2(c)$ est impair pour tout $c$ admissible, donc la classe ne donne aucune coïncidence : cela couvre d'un coup 571 des 1 309 classes (**vérifié par Lean**, `E2Bridge.lean`, théorème `d2_odd` ; que « somme paire » signifie « involution modulo 2 » est une courte preuve écrite). Les jumelles ont une somme impaire et $E\equiv I$ mod 2, et aucun invariant 2-adique de $E$ ne peut les exclure (**preuve écrite**).

**Une recherche lointaine** ([research/11-parallel-agents/S2](research/11-parallel-agents/S2/REPORT.md)). En paramétrant les candidats par le déterminant commun $n$ des deux nœuds, et en calculant $d_2$ exactement en $O(\mathrm{log}\,n)$, il n'y a aucun zéro de $d_2$, donc aucune coïncidence, pour les deux classes ouvertes jusqu'à $n=10^{11}$ : 516 767 887 candidats chacune (**calculé** ; la méthode retrouve toutes les coïncidences connues des classes fertiles essayées). La complétude de cette recherche est une **preuve écrite** (tout candidat est dans la classe de formes de l'agent T, et $n$ est premier avec $a-b=28$ ; [research/11-parallel-agents/CP](research/11-parallel-agents/CP/REPORT.md)), donc l'énoncé ne repose plus que sur des preuves et sur le calcul. Les valeurs de $d_2$ tombent sur des niveaux discrets, tous multiples de 240 ; le niveau 0 n'apparaît jamais et $|d_2|\ge1680$ partout, alors que toutes les classes fertiles atteignent le niveau 0.

**Ouvert.**
1. Y a-t-il d'autres bords pour le cœur du §2 ? Nous conjecturons que non.
2. D'où viennent les premières coïncidences ? Deux conditions nécessaires sont connues (ci-dessus), ainsi que la forme exacte de la question (`Converse.lean`). Savoir si les deux conditions suffisent reste ouvert ; les deux classes de l'écart 28 sont le test.
3. Quelles paires de fractions ont un point de départ, et pas seulement une matrice $\Lambda$ ?
4. Y a-t-il une raison topologique, sur les nœuds eux-mêmes ?

## 10. Synthèse, et ce qu'on en déduit

**En cinq points.**
1. Toute coïncidence $J(A)=u^{-1}\Sigma(B)$ est le début d'une famille infinie (§8, **Lean**). Le recensement des premières coïncidences, pour $a-b$ de 1 à 34, compte 1 309 classes : 166 donnent des coïncidences, 1 141 n'en donnent pas, et 2 sont ouvertes, les jumelles $(1,9,11,2,2)$ et $(1,2,2,11,9)$.
2. Tout se ramène à un seul entier $d_2(c)$, qu'une coïncidence force à s'annuler. C'est une différence de deux sommes de Bernoulli (de type Dedekind) des deux nœuds, c'est-à-dire de deux « intensités » des espaces lenticulaires $L(n,a)$ et $L(n,b)$, qui ont le même groupe fondamental (**preuve écrite**).
3. Les lois locales sont démontrées : une somme du mot paire exclut la classe (571 classes, **Lean**) ; pour les jumelles, $d_2\ne0$ sauf si $n\equiv\pm2 \pmod 7$ (**Lean**).
4. Pour les jumelles, il n'y a aucune coïncidence avec $n\le10^{11}$ (**calculé**, la complétude de la recherche est une preuve écrite).
5. Ce qui reste est global : les classes $n\equiv\pm2 \pmod 7$, au-delà de $10^{11}$.

**Déductions** (chacune dit son degré de certitude).
1. *Les zéros ne sont pas des accidents.* Dans toutes les classes fertiles testées, chaque zéro de $d_2$ est une vraie coïncidence, à tous les ordres (3 059 sur 3 059 et 57 831 sur 57 831, **calculé**), et un vrai point de départ équivaut à une symétrie parabolique supplémentaire : $M$ entrelace deux matrices paraboliques (**preuve écrite**). Un zéro est donc l'existence d'un objet algébrique, pas une valeur atteinte par hasard. Une heuristique qui traite $d_2$ comme aléatoire (de l'ordre de 1 % par décade pour le niveau 0, [research/11-parallel-agents/HE](research/11-parallel-agents/HE/README.md)) est donc probablement trop pessimiste ; la stérilité des jumelles ressemble à une question de rigidité, pas de probabilité (**interprétation**).
2. *Tout ce qui est local se lit sur $m=28$.* $28=2^2\cdot7$ donne les lois en 2 (parité, modulo 16) et en 7, et $28^4+4=730\cdot842$ (identité de Sophie Germain $m^4+4=(m^2-2m+2)(m^2+2m+2)$) donne les premiers 5, 73 et 421 des groupes de classes. Les données 2-adiques ne dépendent que de $m$, que les jumelles partagent avec des classes fertiles (**preuve écrite**). Aucune preuve purement locale ne peut donc exister ; si les jumelles sont stériles, c'est un phénomène global, du genre des échecs du principe de Hasse (**déduction**).
3. *À l'intérieur d'une classe, tous les candidats se ressemblent.* Qu'un point $(\mathrm{tr}\,X,\mathrm{tr}\,G,\mathrm{tr}\,XG)$ de la surface de type Markov soit réalisable ne dépend que de la classe : aucun invariant de classe ne sépare les points de départ des autres (**preuve écrite**, agent MK). Une preuve doit regarder la forme des points de départ, pas la classe.
4. *Une stratégie en découle.* Les points de départ des classes fertiles ont des formes (leurs pompes, leurs traces, leur point sur la surface de type Markov). Pour la forme du plus petit point de départ de la classe fertile la plus proche, $(1,1,1,2,1,2,1,2,6)$, les jumelles ne peuvent pas la réaliser, par un argument de groupe de classes (**preuve écrite**). Si les points de départ n'avaient qu'un nombre fini de formes, toutes exclues de cette façon, les jumelles seraient stériles (**stratégie ouverte**).
5. *L'intensité ne suffit pas, la phase compte.* $d_2$ est un coefficient pair et ne voit pas l'orientation ; les coefficients impairs (la « phase », qui change de signe dans le miroir) séparent toutes les solutions accidentelles des vraies coïncidences (**calculé**). Exiger les deux à la fois est bien plus fort que $d_2=0$ seul, et les jumelles sont chirales (**piste à explorer**).
6. *Un résultat qui dépasse les jumelles.* Le théorème de parité est un test en une addition : si la somme du mot est paire, il n'y a aucune coïncidence (**Lean**). Il exclut presque la moitié des classes, et c'est sans doute le résultat le plus directement utilisable de cette partie.

**Les formes modulaires n'en disent pas plus** ([agent MF](research/11-parallel-agents/README.md#agent-mf-eisenstein-or-cusp-forms-purely-eisenstein)). Sous le sous-groupe d'indice 336 qui conserve l'admissibilité (un conjugué du sous-groupe de congruence de niveau 196), $d_2$ varie par un cocycle de poids 4 dont la classe est purement d'Eisenstein : valeurs propres de Hecke $1+p^3$ pour $p=3,5,11$, aucune partie parabolique (**calculé**). Cette classe est la même pour les jumelles et pour des classes fertiles, elle ne peut donc pas les séparer. Elle ramène quand même la question à une seule orbite, celle de $f_1=(-5,17)$, et à une seule équation de cocycle (**preuve écrite**). [L'agent MU](research/11-parallel-agents/README.md#agent-mu-the-lead-of-murakami-eichler-integrals-a-clean-formula-but-no-bound) écrit $d_2$ comme la limite radiale d'une intégrale d'Eichler de poids 4, une forme modulaire quantique (**calculé numériquement**) ; mais la même forme vaut pour des classes fertiles, qui ont bien des zéros, donc cela seul ne donne aucune borne.

**En images.** Le premier schéma est exact : les fractions colorées selon la parité, et l'axe de $E$ entre ses deux points fixes, racines de $259x^2-183x-116=0$, soit environ $-0{,}403$ et $1{,}110$. Le deuxième est schématique : il montre la forme de la surface $X_0(28)$ (genre 2, 6 pointes) et la boucle fermée que dessine l'axe, mais pas son tracé réel. Le troisième résume l'état des jumelles.

<p align="center"><img src="figures/twins_farey_fr.svg" alt="Le pavage de Farey entre -0,7 et 1,4, avec les fractions colorées selon la parité (impair/impair, impair/pair, pair/impair). Un grand arc doré, l'axe de E, va de -0,403 à 1,110. E modulo 2 garde les trois couleurs." width="860"></p>

<p align="center"><img src="figures/twins_surface_fr.svg" alt="Une surface à deux trous (genre 2) avec six pointes. Une boucle dorée en pointillés passe autour des deux trous : c'est l'axe de E refermé, de longueur environ 13,3. Le tracé est schématique." width="860"></p>

<p align="center"><img src="figures/twins_status_fr.svg" alt="Tableau de l'état des jumelles. Lean : si n n'est pas congru à plus ou moins 2 modulo 7, aucune coïncidence ; zéro double et miroir. Calculé : aucune coïncidence jusqu'à 10 puissance 11 ; |d2| au moins 1680 jusqu'au dénominateur 1000. Preuve écrite : pas d'autre symétrie. Ouvert : n congru à plus ou moins 2 modulo 7 et n au-delà de 10 puissance 11." width="860"></p>

**Ce que nous ferions ensuite.** Rédiger une note courte avec le théorème de parité, la réduction à $d_2$, la loi modulo 7, la recherche jusqu'à $10^{11}$ et la question ouverte posée avec la stratégie des formes, et la soumettre à des spécialistes des sommes de Dedekind, des $q$-rationnels ou des nœuds.
