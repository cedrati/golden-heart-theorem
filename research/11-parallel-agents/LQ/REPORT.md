# LQ — Revue de littérature (q-rationnels, nœuds rationnels, sommes de Dedekind s3, Burau B3)

Agent LQ, 2026-12-29. Sources vérifiées par WebFetch des pages arXiv/éditeur (en général l'abstract seulement, parfois des extraits du texte).
Ce qui n'a pas été vérifié est marqué **[incertain]**.

**Verdict global : aucune source trouvée ne démontre, ni même n'énonce, que d2(c) ≠ 0, ni rien d'équivalent
(non-annulation d'un coefficient de Taylor d'ordre 2 d'un déterminant de q-rationnels, ou non-annulation
d'une différence de s3 de type Hecke).** La conjecture de Lawrence–Rosenstein semble toujours ouverte.
Les outils utiles sont : (i) la formule explicite de B(x) (Ovsienko 2026, Lasker), (ii) la réciprocité et les
relations de Hecke pour les sommes d'Apostol s_{w+1} (Knopp, Parson–Rosen, Fukuhara), (iii) la méthode de Girstmair
pour l'égalité de sommes de Dedekind.

---

## (a) q-rationnels et nœuds / coïncidences de Jones

1. **R. Lawrence, O. Rosenstein, « Jones rational coincidences »**, arXiv:2105.13897 (2021) ; publié dans J. Knot Theory Ramifications,
   DOI 10.1142/S0218216523400151 (Jabłonowski le cite comme JKTR 2025 ; **[incertain : année exacte]**).
   https://arxiv.org/abs/2105.13897
   - Donne des mouvements sur les fractions continues qui préservent le polynôme de Jones. Donne aussi une formule matricielle compacte pour J.
   - **Conjecture** : ces mouvements engendrent toutes les coïncidences. Elle a été vérifiée pour tous les nœuds rationnels de déterminant < 900. Les coïncidences ne sont pas des mutants en général (vérifié avec HOMFLYPT).
   - Pertinence : c'est exactement notre cadre. Je n'ai trouvé **aucune preuve ni réfutation** de la conjecture (2021–2026). Les citations repérées (Diao–Hetyei 2026, Jabłonowski 2026) ne la traitent pas.

2. **Y. Diao, G. Hetyei, « New formulas for the Jones polynomial of a rational link »**, prépublication UNC Charlotte, 22 mars 2026.
   https://math.charlotte.edu/wp-content/uploads/sites/909/2026/04/2026_03.pdf
   - Généralise la formule matricielle de Lawrence–Rosenstein (leur Thm 4.2) aux diagrammes non alternés, via un produit tensoriel de Brylawski coloré. Rappelle que Kanenobu a construit une infinité de nœuds rationnels ayant le même Jones.
   - Ne parle pas de la conjecture LR. Peu utile pour d2.

3. **P. Jouteur, O. Paris-Romaskevich, A. Thomas, « Nuancing the uniqueness of q-rationals »**, arXiv:2607.22308 (2026).
   https://arxiv.org/abs/2607.22308
   - Les q-rationnels sont uniques à conjugaison près : toute représentation irréductible non abélienne de PSL2(Z) est conjuguée à la q-déformée standard. Ils introduisent une famille à deux paramètres (q,t).
   - t=0 donne de nouveaux q-rationnels « gauches », à coefficients positifs. **Prop. 4.10 / Rem. 4.11** : le numérateur donne le Jones du nœud rationnel (a = −q^{-1}, ou a = −q en version gauche).
   - Pertinence : cela confirme notre identification ρ(g)e1 ↔ [c]_q. Ils montrent aussi la palindromie des traces (q ↔ q^{-1}). Rien sur les coïncidences [x]_q = [y]_q ni sur d2.

4. **P. Jouteur, H. Queffelec, « q-Rationals, link invariants and webs »**, arXiv:2602.09426 (fév. 2026).
   https://arxiv.org/abs/2602.09426
   - Construit un invariant [K]_x, spécialisation de HOMFLY-PT en a = q ν_x δ_x. Pour x = 2, on retrouve Jones. La version « gauche » distingue plus de nœuds que Jones (10_22 vs 10_25).
   - Rien sur les nœuds rationnels ni sur LR. Utilité faible.

5. **M. Wakui, « q-deformed integers derived from pairs of coprime integers and its applications »**, arXiv:2209.07724 (2022).
   https://arxiv.org/abs/2209.07724
   - Calcul du Jones normalisé J_{x/a}(q) via des entiers q-déformés (a,x)_q et des sommes de Farey q-déformées. Thm 3.3 : [x/a ♯ y/b]_q = (x,y)_q/(a,b)_q.
   - Les **sommes de Farey** donnent des relations de type déterminant entre voisins. C'est potentiellement utile pour écrire det(M v_c, v_c') de manière combinatoire.

6. **T. Kogiso, M. Wakui**, « A bridge between Conway–Coxeter friezes and rational tangles through the Kauffman bracket polynomials », arXiv:1806.04840 (JKTR 2019 **[incertain : journal/année]**). Et « A characterization of Conway–Coxeter friezes of zigzag type by rational links », Osaka J. Math. 59(2) (2022).
   https://arxiv.org/abs/1806.04840
   - Relie frises de Conway–Coxeter, crochet de Kauffman et tangles rationnels. C'est le contexte historique de l'identification q-rationnels ↔ Jones.

7. **K. Lee, R. Schiffler, « Cluster algebras and Jones polynomials »**, arXiv:1710.08063 (2017, Selecta Math. 2019 **[incertain]**).
   https://arxiv.org/abs/1710.08063
   - Le Jones d'un 2-pont est une spécialisation d'une variable amassée (snake graph), donc le numérateur d'une fraction continue en q = −t^{-1}.
   - Donne aussi le degré, la largeur et les 3 premiers et derniers coefficients. Ces formules de coefficients extrêmes pourraient servir à un argument de non-annulation « par les bords » plutôt qu'en q = 1.

## (b) Coefficients de Taylor en q = 1, rayon de convergence, formes quasi-modulaires

8. **V. Ovsienko, « The q-deformed cross-ratio: modular invariants and Coxeter friezes »**, arXiv:2609.10999 (sept. 2026).
   https://arxiv.org/abs/2609.10999
   - §6.4 : [x]_{e^h} = x + A h + B h² + O(h³), avec A(a/b) = ½(x² − x + 1 − 1/b²). Et :
     B(a/b) = x³/6 − x²/4 + 7x/12 − 1/4 + (1−2x)/(4b²) − 10 s3(a,b).
     Ici s3(a,b) = Σ_{n=1}^{b−1} B̄1(n/b) B̄3(an/b) est la somme d'Apostol de poids 4.
   - Propriétés : périodicité, imparité, réciprocité (6.9) (cas m = 3 d'Apostol). La somme de Lasker vaut −s3.
   - Le q-birapport est PSL2(Z)-invariant. Son développement en h donne des invariants algébriquement indépendants (Lemme 5.1 : jacobien non nul en un point particulier).
   - **Aucun énoncé de non-annulation des coefficients ni de s3.** C'est cependant la source directe de la formule à utiliser. Le Lemme 5.1 montre une technique de non-annulation (jacobien en un point), mais elle est générique, pas pour tout c.

9. **J. Lasker, « First and second derivatives of the q-rationals »**, arXiv:2309.10819 (v4 oct. 2024). Ovsienko 2025 le cite comme J. Algebra 2025 **[incertain]**.
   https://arxiv.org/abs/2309.10819
   - Thm 1.1 : [x]'_{q=1} = ½(x² − x + 1 − f(x)²), où f est la fonction de Thomae.
   - Thm 1.2 : [a/b]''_{q=1} = F(x) + G(x)/b² + 20 Σ ⟨n/a⟩_b H(n/b), avec F = x³/3 − x² + 5x/3 − 1, G = 1 − x, H = x²(1−x). La somme est réécrite comme −s_{1,3}(a,b) (sommes de Choi–Jun–Lee–Lim).
   - Conjecture une forme analogue pour les dérivées supérieures. **Aucun résultat de signe ni de non-annulation.**

10. **L. Leclere, S. Morier-Genoud, V. Ovsienko, A. Veselov, « On radius of convergence of q-deformed real numbers »**, arXiv:2102.00891 (2021, publié vers 2023–24 **[incertain]**).
    https://arxiv.org/abs/2102.00891
    - Conjecture « Hurwitz quantique » : R(x) ≥ (3−√5)/2. Ils prouvent R(x) > 3 − 2√2 pour tout rationnel positif.
    - Concerne le développement en q = 0, pas en q = 1. Non pertinent pour d2.

11. **P. Etingof, V. Ovsienko, « Coefficients of q-real numbers: their combinatorial meaning and growth »**, arXiv:2608.06761 (2026).
    https://arxiv.org/abs/2608.06761
    - Prouve que le rayon de convergence de [x]_q est ≥ (3−√5)/2 (Thm 1.1), via des arbres enracinés ordonnés. Cela semble démontrer la conjecture de LMGOV **[incertain : portée exacte, énoncé vu pour 1<x<2]**.
    - Rien en q = 1.

12. Formes quasi-modulaires : je n'ai trouvé **aucun article** qui relie explicitement les q-rationnels MGO aux formes quasi-modulaires de Zagier. Le lien passe seulement par les sommes de Dedekind (périodes d'Eisenstein).
    - Proche : **P. Tranbarger, « Higher weight generalized Dedekind sums »**, arXiv:2512.17139 (2025). https://arxiv.org/abs/2512.17139
    - Il traite des sommes de Dedekind généralisées comme intégrales de périodes d'Eisenstein à caractères : quasi-modularité, réciprocité de Fricke, **intégralité** (tables de r tel que les sommes normalisées soient dans rZ).
    - Ce sont des sommes à caractères, pas directement s3. Mais les **résultats d'intégralité/dénominateurs** sont le type d'outil qu'il faut pour un argument de non-annulation modulo p.

## (c) Non-annulation / égalités de sommes de Dedekind, relations de Hecke

13. **Relations de Hecke pour les sommes d'Apostol (Knopp ; Parson–Rosen)**, citées par **S. Fukuhara, « Hecke operators on weighted Dedekind symbols »**, arXiv:math/0412090 (2004, hors fenêtre mais fondamental). https://arxiv.org/abs/math/0412090
    - Thm 8.1 (attribué à Knopp, Parson–Rosen) :
      Σ_{ad=n, d>0, b mod d} d^w s_{w+1}(ak+bh, dh) = σ_{w+1}(n) s_{w+1}(k,h).
      Cela vient de ce que G_{w+2} est propre pour T_n, de valeur propre σ_{w+1}(n).
    - Pour s3 : w = 2, donc poids d² ; 196 = 14² correspond au terme d = 14.
    - **Très pertinent** pour notre différence 196 s3(z,14Y) − s3(14z,Y). Ces deux termes ressemblent aux termes extrêmes (d = n et a = n) de T_14 appliqué à s3. Avec cette identité, on peut réécrire la différence comme σ3(14) s3 moins les termes intermédiaires (d = 2, 7, et b ≠ 0). On peut aussi l'exprimer par réciprocité.
    - **Attention aux conventions** : l'ordre des arguments (k,h) et le sens a/d sont à revérifier dans Parson–Rosen. **[incertain]**
    - Ne prouve pas la non-annulation, mais donne une **structure** exploitable : par exemple la différence est contrôlée par des sommes en dh avec h fixé.

14. **K. Girstmair, « On the equality of Dedekind sums »**, arXiv:2102.06374 (2021). https://arxiv.org/abs/2102.06374
    Et « On Dedekind sums with equal values », arXiv:1404.4428 ; « Equality of Dedekind sums mod Z, 2Z, 4Z », arXiv:1408.3225 ; « Equality of Dedekind sums modulo 24Z », arXiv:1609.08282.
    - Pour les sommes **classiques** s(c,b) : l'égalité S(c,b) = S(d,b) équivaut à ce qu'une autre somme S(1+ct, bt) prenne une valeur précise. Il construit des suites infinies d'égalités non triviales et étudie l'égalité **modulo Z, 2Z, 4Z, 24Z**.
    - **Pertinence** : c'est la méthode la plus proche d'une preuve de non-annulation. Il faut montrer que l'entier d2 n'est pas ≡ 0 modulo un petit entier, via des congruences pour b³·s3 (analogues des congruences de Rademacher pour 6b·s(a,b)). Je n'ai trouvé aucun travail qui fasse cela pour s3. **Il y a donc des égalités non triviales de sommes de Dedekind : la non-annulation de d2 ne peut pas être « générique », il faut un argument arithmétique.**

15. Divers sans apport direct :
    - Y. Simsek, « Exponential generating functions for Apostol–Dedekind and related sums », arXiv:2610.03868 (oct. 2026) : nouvelles formules, rien sur la non-annulation.
    - T. Kim et al., « Identities on poly-Dedekind sums », arXiv:2009.04853 (2020).

## (d) Spécialisation de Burau pour B3 et noyau

16. **S. Morier-Genoud, V. Ovsienko, A. Veselov, « Burau representation of braid groups and q-rationals »**, arXiv:2309.04240 (2023 ; IMRN 2024 **[incertain]**). https://arxiv.org/abs/2309.04240
    - Avec q = −t, Burau projectif = PSL2(Z)_q (Prop. 10).
    - **Thm 1** : ρ3 en t0 est fidèle ssi −t0 ∉ Σ*, où Σ* est l'ensemble singulier des q-rationnels ∪ {1}. **Thm 2** : fidèle hors de l'anneau 3−2√2 ≤ |t| ≤ 3+2√2. **Conj. 1** : anneau (3−√5)/2 ≤ |t| ≤ (3+√5)/2.
    - Lemme 11 : si le coefficient S(t) en bas à gauche est identiquement nul, β ∈ ⟨σ1, (σ1σ2)³⟩.
    - Pertinence pour d2 : notre ρ est cette représentation. Le Lemme 11 caractérise quand une entrée s'annule identiquement, ce qui est un analogue « ordre 0 » de notre problème. Rien en ordre 2 en q = 1.

17. **S. An, « Faithful specializations of the Burau representation »**, note MIT, mai 2025. https://www.mit.edu/~anser/files/burau.pdf
    - Ping-pong : fidèle pour t < 0, t ≠ −1. En t = −1, le noyau vers SL2(Z) est ⟨(σ1σ2σ1)^4⟩.
    - Rappelle la classification de N. Scherich, « Classification of the discrete real specializations of the Burau representation of B3 », arXiv:1801.08203 (2018).

18. **V. Bharathram, J. Birman, « On the Burau representation of B4 »**, Involve 14(1) (2021) 143–154. https://msp.org/involve/2021/14-1/involve-v14-n1-p08-p.pdf
    - **Attention : c'est B4, pas B3.** Article d'exposition plus un résultat partiel en faveur de la fidélité de Burau pour B4. Il n'est pas pertinent pour d2.
    - Note : une prépublication « The Burau representation of the braid group is faithful for n = 4 », arXiv:2607.05283 (2026), apparaît dans les résultats de recherche. **[non lue, non vérifiée]**

19. **P. Jouteur, « Burau representation of B4 and quantization of the rational projective plane »**, arXiv:2407.20645, C. R. Math. (2025), DOI 10.5802/crmath.702. https://arxiv.org/abs/2407.20645
    - Action de B4 sur P²(Z(q)). Plongements de P¹ q-déformé compatibles avec les q-rationnels MGO.
    - Non pertinent pour d2.

20. **D. Lee, « On the Burau representation of B3 modulo p »**, arXiv:2406.14538 (2024). https://arxiv.org/abs/2406.14538
    - Fidélité de Burau B3 mod p décidable ; fidèle pour p ≤ 13.
    - Pertinence indirecte : si l'on veut un argument « d2 ≢ 0 mod p », la structure de l'image mod p (Thm 3.11, produit libre) pourrait servir. **[spéculatif]**

---

## Ce qui pourrait concrètement aider à prouver d2 ≠ 0

- Écrire d2 à partir de B(x) (Ovsienko §6.4, Lasker Thm 1.2) : d2 = combinaison polynomiale explicite en (a,b,a',b') + combinaison linéaire de s3.
- Réduire les termes s3 avec la réciprocité d'Apostol (Ovsienko (6.9)) et la relation de Hecke de Knopp/Parson–Rosen (item 13). Le facteur 196 = 14² suggère fortement T_14.
- Chercher une congruence : multiplier par b³ (ou 6b³) pour rendre s3 entier, puis montrer d2 ≢ 0 mod 2, 3 ou 5. Cela suit le modèle de Girstmair (mod Z, 2Z, 24Z) et des congruences de Rademacher pour s.
- Girstmair montre qu'il existe des égalités non triviales de sommes de Dedekind. Il faut donc vérifier numériquement que d2 ne s'annule jamais sur une grande plage avant d'investir dans une preuve.
- Les formules de Lee–Schiffler pour les 3 premiers et derniers coefficients du Jones offrent une voie alternative : non-annulation par les coefficients extrêmes plutôt qu'en q = 1.

## Résumé (10 lignes)

1. Aucune source (2019–2026) ne prouve ni n'énonce la non-annulation de d2, ni d'une différence de s3 de type Hecke.
2. La conjecture de Lawrence–Rosenstein (2021, JKTR) semble toujours ouverte. Aucune preuve ni réfutation trouvée.
3. Ovsienko 2609.10999 (§6.4) donne B(x) explicitement avec −10 s3(a,b), plus la réciprocité d'Apostol. C'est la formule de base.
4. Lasker 2309.10819 donne une preuve indépendante de [a/b]'' en q = 1, via une somme équivalente à −s3. Aucun résultat de signe.
5. La relation de Hecke de Knopp/Parson–Rosen (Fukuhara math/0412090, Thm 8.1) explique le facteur 196 = 14² : à exploiter.
6. Girstmair (2102.06374 et suites) : les égalités de sommes de Dedekind classiques existent et s'étudient mod Z, 2Z, 24Z. Modèle pour un argument « d2 ≢ 0 mod p ».
7. Jouteur–Paris-Romaskevich–Thomas 2607.22308 confirment le lien q-rationnels ↔ Jones (Prop. 4.10) et l'unicité à conjugaison près.
8. MGOV 2309.04240 : Burau B3 fidèle en t0 ssi −t0 n'est pas un pôle des q-rationnels. Le Lemme 11 traite l'annulation identique d'une entrée.
9. Bharathram–Birman porte sur B4 (pas B3) et n'est pas utile. LMGOV et Etingof–Ovsienko concernent q = 0, pas q = 1.
10. **Les 3 références les plus utiles** : Ovsienko arXiv:2609.10999 ; Parson–Rosen/Knopp via Fukuhara arXiv:math/0412090 (Hecke pour s_{w+1}) ; Girstmair arXiv:2102.06374 (égalité de sommes de Dedekind).
