# Rapport L — Bibliographie : orbite de ∞ (q-rationnels / Burau B3), coïncidences Jones ↔ q-dénominateurs

Recherches : 20 requêtes WebSearch (dont 3 en mode extended) et environ 22 WebFetch (arXiv, CRIS HUJI, AMS). Je n'ai lu certains textes longs qu'en partie : c'est signalé à chaque fois.

## Verdict global
- **Rien trouvé** dans la littérature sur la question précise : « existe-t-il c tel que M·v_c ∝ v_{c'} » pour M = ρ(h)K0 − I. Je n'ai trouvé aucun énoncé d'intersection d'une droite (ou d'une image par une matrice non unimodulaire) avec l'orbite de ∞.
- **Rien trouvé non plus** comme test intrinsèque « un couple (A,B) de polynômes est-il un q-rationnel ? ». Plusieurs articles définissent les q-rationnels comme une orbite, sans donner de critère. En revanche, un **théorème d'unicité** rend ce test trivial pour UN point donné (voir §A).
- Il existe des théorèmes d'**égalité entre q-dénominateurs** de fractions différentes et une **identité Jones = numérateur gauche renversé**. C'est le cadre naturel des coïncidences « nœud = fraction », mais aucun article n'énonce de coïncidence Jones(nœud s/(−a)) = S_{b/s}.

## A. Unicité / reconnaissance d'un point de l'orbite de ∞
1. **P. Jouteur, *Symmetries of the q-deformed real projective line*, arXiv:2503.02122 (2025, v2 2026).** https://arxiv.org/abs/2503.02122
   - Prop. 1.1 : seules deux déformations de ∞, (1,0) (droite) et (1,1−q) (gauche), ont une orbite contenant, pour tout x ∈ P¹(Q), **exactement un** élément f_x avec f_x(1) = x.
   - L'article étend l'action à PGL2(Z) via N_q (déformation de x ↦ −x) puis à PGL2(Z)×Z2 (q ↦ 1/q, échange gauche/droite), et prouve l'injectivité de la déformation.
   - Aucun critère d'appartenance n'est donné.
2. **P. Jouteur, O. Paris-Romaskevich, A. Thomas, *Nuancing the uniqueness of q-rationals*, arXiv:2607.22308 (2026).** https://arxiv.org/abs/2607.22308
   - Toute représentation irréductible non abélienne de PSL2(Z) → PSL2(C) est conjuguée à ρ_q (Th. 2.8), et de même sur un anneau commutatif (Th. 2.13).
   - Il existe une famille ρ_{q,t} à deux paramètres, et exactement deux déformations équivariantes redonnent les q-entiers.
   - Prop. 4.10 : pour x > 1, le numérateur de la déformation « (q,0) droite » est, au signe et à une puissance de q près, le polynôme de Jones du nœud rationnel de x.
   - Aucun test d'appartenance.
3. **S. Morier-Genoud, V. Ovsienko, *q-deformed rationals and irrationals*, arXiv:2503.23834 (2025, notes de cours).** https://arxiv.org/abs/2503.23834
   - Th. 5 : unicité de l'application équivariante Q∪{∞} → Q(q) avec 0 ↦ 0.
   - Positivité, unimodalité et palindromie des traces.
   - Burau et Jones sont explicitement laissés hors du champ du texte.
4. **V. Ovsienko, *The q-deformed cross-ratio: modular invariants and Coxeter friezes*, arXiv:2609.10999 (sept. 2026).** https://arxiv.org/abs/2609.10999
   - Birapport q-déformé invariant par PSL2(Z), avec cr_q(Mx) = cr_q^{det M}(x).
   - Ses coefficients en h (q = e^h) forment une suite algébriquement indépendante d'invariants.
   - **Ils ne séparent pas les orbites** : famille infinie X_n avec cr_q = −q (Prop. 5.3).
   - Pas de test d'appartenance à P¹(Q(q)). Inutile pour décider vos classes.
5. **A. Sikora, *Tangle equations, the Jones conjecture, slopes of surfaces in tangle complements, and q-deformed rationals*, Canad. J. Math. (2023/24), arXiv:2005.08162.** https://arxiv.org/abs/2005.08162
   - Un système d'équations de tangles encadrés a **au plus une** solution rationnelle encadrée.
   - Le crochet de Kauffman normalisé {T}_q d'un tangle rationnel coïncide avec le q-rationnel de MO.
   - Unicité seulement, **pas de critère d'existence** de solution. C'est l'analogue topologique le plus proche de votre problème : une équation de type « tangle × fraction = fraction », à solution unique si elle existe.

**Conséquence pratique (mon raisonnement, pas un énoncé de la littérature) :**
- Chaque v_x = ρ(g)e1 est une colonne d'une matrice de déterminant 1 sur Z[u^±]. Il est donc unimodulaire et ne s'annule en aucun u ∈ C*.
- La spécialisation u = 1 redonne l'action standard de PSL2(Z), et le stabilisateur de ∞ est ⟨T⟩, fixé par ρ(T). La spécialisation est donc injective sur l'orbite.
- **Décider si un point donné (A:B) est dans l'orbite** : rendre (A,B) primitif sur Q[u^±], poser x = A(1)/B(1), calculer v_x, comparer à une unité près. C'est un algorithme fini.

## B. Pistes de décision pour « ∃ c ? » (mon raisonnement, à vérifier — rien de tel dans la littérature)
- Si M v_c = λ v_{c'}, alors λ ∈ Z[u^±] (car v_{c'} est unimodulaire), et λ est le contenu de M v_c.
- **u = 1** : si λ(1) ≠ 0, alors c' = M(1)·c (Möbius rationnel).
- **u = −1 (q = 1 aussi)** :
  - ρ(T)(−1) = −T^{−1} et ρ(S)(−1) = S. Donc ρ(g)(−1) = D g D projectivement, avec D = diag(1,−1), et v_x(−1) ∝ (−x : 1).
  - Si λ(−1) ≠ 0, alors −c' = M(−1)·(−c).
- **Combinaison des deux** : M(1)·c = D M(−1) D·c. C'est une équation quadratique en c, avec au plus 2 solutions rationnelles, sauf si les deux Möbius sont égales.
- **Application à M = ρ(h)K0 − I** :
  - K0(±1) = K0(1) = (0,1;1,0), et D K0 D = −K0.
  - On obtient D M(−1) D = −ε·A K0 − I, avec A = ρ(h)(1) et ε = (−1)^{(somme des exposants de T dans h)} (signe à recalculer avec votre convention).
  - Si ε = +1 (somme paire) : D M(−1) D = −A K0 − I ≠ M(1). Il y a alors **au plus 2 candidats c** (racines rationnelles d'une quadratique), à tester par l'algorithme fini du §A.
  - Si ε = −1 (somme impaire) : D M(−1) D = A K0 − I = M(1), et u = −1 n'apporte rien.
- **Cas λ(±1) = 0** : alors c est dans le noyau de M(±1), ce qui n'est possible que si det M(±1) = −tr(A K0) = 0. C'est un sous-cas fini à traiter à part. Vos conditions d'idéaux de contenu s'y rattachent probablement.
- **Autres spécialisations** :
  - Byakuno–Ren–Yanagawa (ci-dessous) : le groupe spécialisé en q = ζ_n est **fini** pour n = 2, 3, 4, 5. Spécialiser en u avec u² = ζ_n donne donc une orbite de ∞ finie, d'où des **congruences nécessaires sur c**.
  - Les facteurs cyclotomiques Φ_d | S_{r/s} se caractérisent par l'orbite de ∞ sous la clôture normale de R^d (Miyamoto). Cela donne des tests d'obstruction mod d.
- **Conditions à vérifier** :
  - la convention u vs q (ici ρ(T)·x = u²x + u, soit un renormalisé monomial du q-rationnel standard) ;
  - le cas des q-rationnels « gauches » si v_{c'} est pris de ce type.

## C. Coïncidences Jones ↔ numérateurs / dénominateurs
6. **R. Lawrence, O. Rosenstein, *Jones rational coincidences*, J. Knot Theory Ramif. 34(3) (2025) 2340015, DOI 10.1142/S0218216523400151, arXiv:2105.13897.** https://arxiv.org/abs/2105.13897
   - Mouvements sur les fractions continues qui préservent le polynôme de Jones à une variable des nœuds rationnels.
   - **Conjecture** (non prouvée) : ces mouvements engendrent toutes les coïncidences ; vérifiée pour déterminant < 900.
   - La plupart des paires obtenues ne sont pas mutantes (contrôle par HOMFLYPT).
   - Nouvelle formule de Jones, avec moins de termes, à partir de la fraction continue.
   - Ne traite pas Jones = dénominateur d'une autre fraction. Je n'ai trouvé **aucune suite** (l'entrée « Jones rational coincidences 2 » sur CRIS est le même article).
7. **X. Ren, K. Yanagawa, *Transposes in the q-deformed modular group and their applications to q-deformed rational numbers*, arXiv:2502.02974 (2025).** https://arxiv.org/abs/2502.02974 — **la plus utile pour les coïncidences.**
   - q-transposée et q-transposée orthogonale restent dans PSL_q(2,Z).
   - Dénominateurs gauches : **S♭_{r/s} = S♭_{r'/s} si rr' ≡ 1 mod s**, et réciproques si rr' ≡ −1 mod s. Relations analogues pour R♭.
   - Identités **J_α(q) = q R♯_α + (1−q) S♯_α** et **J_α = (R♭_α)^∨** (polynôme réciproque).
   - Palindromie : J_α palindromique ⇔ s² ≡ −1 mod r.
   - Ces identités devraient permettre de réécrire « Jones(s/(−a)) = S_{b/s} » en une égalité de (numérateur gauche)^∨ = dénominateur, puis d'utiliser les symétries de transposée. La coïncidence elle-même n'est pas énoncée dans l'article.
8. **T. Kogiso, K. Miyamoto, X. Ren, M. Wakui, K. Yanagawa, *Arithmetic on q-deformed rational numbers*, Arnold Math. J. (2024/25), arXiv:2403.08446.** https://arxiv.org/abs/2403.08446
   - S_{r/s} = S_{r'/s} si rr' ≡ −1 mod s (convention droite dans leur énoncé).
   - Réciproque conjecturée pour s premier, et **fausse** en composé : S_{5/24} = S_{11/24}. Il existe donc des coïncidences de dénominateurs « exotiques ».
   - S palindromique ⇔ r² ≡ 1 mod s.
   - J_α = qR_α + (1−q)S_α, valeurs de S et J en ω et i, conjecture d'irréductibilité de S_{a/p} (degré des facteurs ≥ 7).
9. **M. Wakui, *q-deformed integers derived from pairs of coprime integers and its applications*, arXiv:2209.07724 (2022).** https://arxiv.org/abs/2209.07724
   - Entiers (a,b)_q, dénominateur de la somme de Farey ; (a,x)_q = N_q((a+x)/a).
   - Th. 4.3 : J_{x/a}(q) = q²(a, x−a)_q − (q−1)(a,x)_q. C'est un pont direct entre Jones et les dénominateurs d'autres fractions.
   - Pas de critère général.
10. **T. Kogiso, M. Wakui, *A bridge between Conway–Coxeter friezes and rational tangles through the Kauffman bracket polynomials*, J. Knot Theory Ramif. (2019), arXiv:1806.04840**, et **K. Lee, R. Schiffler, *Cluster algebras and Jones polynomials*, Selecta Math. (2019), arXiv:1710.08063.**
    - Jones des 2-ponts comme spécialisations de variables d'amas / fractions continues.
    - C'est le contexte de base, sans rien sur l'existence de coïncidences.
11. **T. Kanenobu, T. Sumi, *Polynomial invariants of 2-bridge knots through 22 crossings*, Math. Comp. 60 (1993) 771–778.** https://doi.org/10.1090/S0025-5718-1993-1176711-4
    - Tables de toutes les paires de 2-ponts (≤ 22 croisements) partageant Jones, HOMFLY, Kauffman, etc.
    - Données expérimentales utiles pour tester des classes ; je n'ai vu que le résumé.
    - Kanenobu (Proc. AMS 1986) construit une infinité de nœuds de même polynôme, mais pas des 2-ponts.
12. **P. Jouteur, H. Queffelec, *q-rationals, link invariants and webs*, arXiv:2602.09426 (2026).**
    - Invariants [K]_x interpolant les invariants de Reshetikhin–Turaev ; x = 2 redonne Jones.
    - Aucun énoncé sur numérateurs ou dénominateurs. Hors sujet pour la décision.
13. **K. Miyamoto, *Cyclotomic factors and irreducibility of the denominators of q-deformed rational numbers*, arXiv:2609.33703 (2026).** https://arxiv.org/abs/2609.33703
    - Φ_d | S_{r/s} ⇔ r/s ∈ orbite de ∞ sous la clôture normale de R^d (groupe triangle (2,3,d)).
    - Irréductibilité de S_{a/n} hors facteurs cyclotomiques pour a ∈ {2,3,4,6}.
    - Utile comme **obstruction** : comparer les facteurs cyclotomiques des deux membres d'une coïncidence candidate.
14. **T. Byakuno, X. Ren, K. Yanagawa, *Applications of the finite specializations of the q-deformed modular group*, arXiv:2603.08439 (2026).** https://arxiv.org/abs/2603.08439
    - G_q(ζ) est fini ⇔ ζ = ζ_n avec n ∈ {2,3,4,5}. Par exemple G_q(ζ_5) ≅ SL(2,F_5)×C_5.
    - L'ensemble des valeurs spéciales des Jones normalisés est fini ⇔ n = 2..6.
    - Base des tests de congruence du §B.
15. **J. Jouteur, O. Paris-Romaskevich, A. Thomas, *Plane geometry of q-rationals and Springborn operations*, arXiv:2603.04295 (2026).**
    - Th. D : le pgcd numérateur/dénominateur d'une combinaison quadratique (somme de Springborn) est donné par un **q-déterminant de Farey**.
    - Potentiellement utile pour prédire le contenu λ de M v_c, donc vos conditions d'idéaux de contenu.
    - Lu en partie seulement (100k/150k caractères).
16. **A. Bapat, L. Becker, A. Licata, *q-deformed rational numbers and the 2-Calabi–Yau category of type A2*, Forum Math. Sigma 11 (2023), arXiv:2202.07613.**
    - Les q-rationnels droits et gauches sont des orbites de B3 sur le bord d'une compactification de l'espace de stabilité. Ils s'obtiennent par des fonctionnelles occ_q ou hom sur les objets sphériques.
    - Le numérateur gauche correspond au numérateur de Jones (au signe près).
    - Caractérisation homologique, mais **pas de critère polynomial explicite**.

## D. Fidélité / discrétion de Burau dans l'anneau
17. **Morier-Genoud, Ovsienko, Veselov, IMRN 2024, arXiv:2309.04240.**
    - ρ_3^{t0} est fidèle ⇔ −t0 ∉ Σ ∪ {1}, où Σ est l'ensemble des pôles complexes des q-rationnels.
    - Fidélité hors de 3−2√2 ≤ |t| ≤ 3+2√2 ; conjecture d'un anneau (3−√5)/2 ≤ |t| ≤ (3+√5)/2.
    - Dans les parties lues (~200k/246k caractères), rien sur Jones ni sur la décision d'appartenance.
18. **A. Elzenaar, J. Gong, G. Martin, J. Schillewaert, *Bounding deformation spaces of Kleinian groups with two generators*, arXiv:2405.15970 (2024–25).** https://arxiv.org/abs/2405.15970
    - **Prouve une version renforcée de la conjecture de MOV** : avec z = √μ − 1/√μ, si |z ± √(z²+3)| ≥ 3, la spécialisation est fidèle (μ ≠ 0, −1).
    - Région non annulaire, optimale aux cusps 1/2 (μ = (3+√5)/2) et 3/2 (μ = −1).
19. **P. Etingof, *On q-real and q-complex numbers*, arXiv:2508.08440 (2025).** https://arxiv.org/abs/2508.08440
    - Convergence de [x]_q pour |q| < 3−2√2, puis < 2−√3 via EGMS.
    - Réfute la partie « inégalité stricte hors orbite du nombre d'or » de la conjecture de Leclere–Morier-Genoud–Ovsienko–Veselov (une infinité non dénombrable de contre-exemples).
    - Propose des q-complexes [τ]_q.
20. **P. Etingof, V. Ovsienko, *Coefficients of q-real numbers: their combinatorial meaning and growth*, arXiv:2608.06761 (2026).**
    - **Prouve R(x) ≥ (3−√5)/2 pour tout x > 0** : le nombre d'or a le plus petit rayon de convergence (q-Hurwitz).
    - Ses coefficients majorent ceux de tous les x ∈ (1,2).
    - Le point de départ est Leclere–Morier-Genoud, *On radius of convergence of q-deformed real numbers*, arXiv:2102.00891.
21. **V. Bharathram, J. Birman, T. Brendle, *The Burau representation is faithful for n = 4*, arXiv:2607.05283 (2026).**
    - Annonce la fidélité de Burau pour B4 (donc de la représentation de Jones de B4), avec une nouvelle preuve topologique pour B3.
    - Ne traite pas les spécialisations. Pas d'impact direct sur votre problème.

## E. Problèmes de décision (groupes de matrices)
- Gurevich–Schupp, *Membership problem for the modular group* (SIAM J. Comput. 2007) : appartenance dans PSL2(Z), en temps polynomial.
- Bell–Hirvensalo–Potapov : appartenance pour les sous-semi-groupes de GL2(Z), NP-complète.
- Thèse de R. Dong (Oxford) : sous-semi-groupes de groupes infinis.
- Ces travaux portent sur des matrices **entières**. **Rien trouvé** sur l'appartenance à une orbite dans P¹(Q(u)) sous un groupe de matrices de Laurent, ni sur l'intersection droite/orbite. Comme ρ est fidèle sur PSL2(Z), ce sont de toute façon la spécialisation u = ±1 et l'unicité du §A qui ramènent le problème au cas entier.

## Ce qui pourrait servir concrètement
1. L'unicité (Jouteur Prop. 1.1, MO Th. 5, Sikora) : chaque point candidat se teste par un algorithme fini.
2. La double spécialisation u = ±1 (§B, à vérifier) : pour h de somme d'exposants de T paire, au plus 2 candidats c. Sinon, il faut des spécialisations aux racines de l'unité (groupes finis, Byakuno–Ren–Yanagawa) pour obtenir des congruences.
3. Les symétries de Ren–Yanagawa et KMRWY (rr' ≡ ±1 mod s), et J = (R♭)^∨ : pour reformuler et prédire les coïncidences.
4. Les facteurs cyclotomiques (Miyamoto) et le pgcd par q-déterminant de Farey (Jouteur–Paris-Romaskevich–Thomas) : obstructions et contenu.
5. Les tables Kanenobu–Sumi et Lawrence–Rosenstein : données de test.
