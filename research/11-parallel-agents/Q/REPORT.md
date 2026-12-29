# Piste Q : q-rationnels de Morier-Genoud–Ovsienko et q-birapport d'Ovsienko

Agent Q, 29/12/2026. Rien n'est commité. Scripts dans ce dossier ; ils importent `../C/lib.py`. Les sorties sont dans les fichiers `*.txt` du même nom.

Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Classe étudiée : les jumelles (1,9,11,2,2), avec E = (−575,−232;−518,−209), m = 28, A = E − I et R = A/m.

Conventions :
- q = u² et u = eᵗ, donc h = log q = 2t ;
- x = u·[c]_q, x' = u·[c']_q, M = (m_ij) ;
- « d₂ brut » désigne d₂ calculé avec f' = Af/m non normalisé. On a d₂(pkl) = sgn(N'_brut)·d₂ brut.

## 0. En bref

1. **v_c est un q-rationnel.** v_c[0]/v_c[1] = u·[c]_{u²}.
   - Statut : démontré (preuve écrite, §1) ; calculé sur 3 014 c.
2. **D_c(u) = v_c[1]·v_{c'}[1]·(m₂₁x + m₂₂)·(M·x − x')**, où M·x désigne l'action de Möbius.
   - Donc D_c ≡ 0 ⟺ M envoie u[c]_q sur u[c']_q.
   - Statut : démontré.
3. **d₂ via les A, B d'Ovsienko.** On a d₂ = N·N'·[t²]F, avec F = m₁₂ + m₁₁x − m₂₂x' − m₂₁xx', et x = c + (c + 2A(c))t + (c/2 + 2A(c) + 4B(c))t² + O(t³).
   - Statut : démontré ; calculé, **43 578/43 578** points du pkl, exact.
   - Forme close : **d₂ brut = 4m[N²B(c) − N'²B(c')] + (terme en A)**, c'est-à-dire
     **d₂ brut = −40m[N²s₃(e,N) − N'²s₃(c')] + P(e,N)/(N·N')**, avec P explicite (§3).
   - Statut : calculé, 3 000/3 000.
   - C'est le théorème W1 de W, retrouvé par une autre voie, et non un résultat nouveau.
4. **Fait structurel.** K₀ρ(g)K₀⁻¹ = ±ρ(WgW) (démontré). Donc P := ρ(h)K₀ vérifie P² = (u² − 1 + u⁻²)·(±ρ(E²)).
   - Les points fixes de P, donc ceux de M = P − I, sont X± = u·[ξ±]_q, où ξ± sont les points fixes de E.
   - Statut : démontré, modulo un résultat cité de Leclere–Morier-Genoud ; calculé à 15 chiffres pour u = 0,95, 0,8 et 0,5.
5. **Lien avec Ovsienko (question 3).** d₂ est, à un facteur près, le coefficient d'ordre 2 d'un q-birapport :
   **d₂ brut(c) = m·Q_E(e,N)·[t²]G / (E₂₁·κ₀·(ξ₋ − ξ₊))**, avec :
   - G(u) = κ_M(u) − cr_q(c, c'; ξ₊, ξ₋) ;
   - κ_M = μ₊/μ₋, le rapport des valeurs propres de M ;
   - Q_E(x,y) = 518x² − 366xy − 232y².
   G₀ = G₁ = 0 identiquement.
   - Statut : démontré (preuve écrite, §4) ; calculé, rapport constant à 20 chiffres sur 25 points.
6. **Pour la non-annulation**, on obtient une reformulation, pas une preuve. d₂(c) = 0 ⟺ cr_q(c, Rc; ξ₊, ξ₋) ≡ κ_M(q) mod h³.
   La relation d'Ovsienko cr⁽ⁿ⁾(gx) = det(g)ⁿ·cr⁽ⁿ⁾(x), appliquée à g = E, **explique l'anti-invariance d₂(Ec) = −d₂(c)** (§5).
   La non-annulation reste une **conjecture**.

## 1. v_c et les q-rationnels (démontré, preuve écrite)

On pose Δ = diag(u, 1), T_q = (q,1;0,1) et S_q = (0,−1;q,0). Ce sont les matrices de Morier-Genoud–Ovsienko, avec q = u². Un calcul direct donne :
- ρ(T) = u⁻¹·Δ T_q Δ⁻¹ ;
- ρ(S) = u⁻¹·Δ S_q Δ⁻¹.

Pour un mot g = ∏ T^{n_i}S, on a donc ρ(g) = u^{−ℓ(g)}·Δ g_q Δ⁻¹, avec ℓ(g) = Σn_i + #S. L'homographie de g_q envoie ∞ sur [g·∞]_q, par la définition récursive :
- [x+1]_q = q[x]_q + 1 (car T_q : X ↦ qX + 1) ;
- [−1/x]_q = −1/(q[x]_q) (car S_q : X ↦ −1/(qX)) ;
- [∞]_q = ∞.

On fait une récurrence sur la longueur du mot. La bonne définition de [·]_q, c'est-à-dire l'indépendance vis-à-vis du mot, est le théorème de Morier-Genoud–Ovsienko (cité). Elle n'est d'ailleurs pas nécessaire ici, puisque lib.rho fixe un mot.

Conséquences :
- v_c = ρ(g)e₁ = u^{−ℓ}·(u·𝓡_c(q), 𝓢_c(q)), avec g_q e₁ = (𝓡_c, 𝓢_c). Le dénominateur v_c[1] est donc u^{−ℓ}·𝓢_c(q), la « norme » de [c]_q, et v_c[0]/v_c[1] = u[c]_q. ∎
- On a aussi vérifié par calcul :
  - l'identité, en 4 valeurs rationnelles de u, sur 3 014 c ;
  - l'identité symbolique (sympy) sur 11 c ;
  - les formules A, B d'Ovsienko (eq. 6.14–6.15, avec s₃ = Σ B₁(n/b)B₃(an/b)), contre le développement en série exact de [x]_{eʰ}, sur 800 c ;
  - la réciprocité de s₃ (eq. 6.9), utilisée pour un calcul rapide.

  Voir `check1_qrat.txt`.

## 2. D_c exactement (démontré)

On a det(Mv, v') = v₁v₁'·(m₁₁x + m₁₂ − x'(m₂₁x + m₂₂)), avec x = v₀/v₁. Le facteur (m₁₁x + m₁₂ − x'(m₂₁x + m₂₂)) vaut (m₂₁x + m₂₂)·(M·x − x'). D'où :

**D_c(u) = u^{−ℓ(g)−ℓ(g')}·𝓢_c(q)·𝓢_{c'}(q)·(m₂₁x + m₂₂)·(M·x − x')**, avec x = u[c]_q et x' = u[c']_q.

## 3. d₂ via Ovsienko (démontré ; calculé)

- D = O(t²), résultat acquis des pistes précédentes, et v₁(1) = N, v₁'(1) = N'. Donc d₂ = Q(1) = [t²]D = N·N'·[t²]F.
- [c]_{e^{2t}} = c + 2A·t + 4B·t², puis on multiplie par eᵗ.
- Les jets de M en u = eᵗ (calculés) sont :
  - m₁₁ = −576 − 750t − 26190t² ;
  - m₁₂ = −232 + 366t − 10328t² ;
  - m₂₁ = −518 + 366t − 21647t² ;
  - m₂₂ = −210 + 750t − 9730t².
- F₀ = F₁ = 0 symboliquement, et la vérification sur le pkl est exacte (`check2_d2.txt`).
- Coefficients de B (démontré par det A = m²) :
  - devant B(c) : N·N'·4(A₁₁ − A₂₁c') = 4mN² ;
  - devant B(c') : −4(A₂₂ + A₂₁c)·N·N' = −4mN'².
- Avec B = (partie polynomiale) − 10s₃ :
  - **d₂ brut = −1120·[N²s₃(e,N) − N'²s₃(a,b)] + P**, avec P = −(−10485791N⁴ − 74992560N³e − 178643015N²e² − 141717990Ne³ + 50764e⁴ + 152292)/(147N(15N + 37e)) ;
  - noter que 15N + 37e = −2N'_brut ;
  - vérifié exactement sur 3 000 points (calculé).
- Cohérence avec W1 et B2 : le terme en s₃ est le même que 40m[N'²s₃(c') − N²s₃(c)] dans W.

## 4. d₂ comme coefficient d'un q-birapport

**(a) Lemme (démontré, calcul symbolique sur les générateurs, `check4_cr.txt`).**
- K₀ρ(T)K₀⁻¹ = ρ(WTW), avec WTW = (1,0;1,1) = ST⁻¹S⁻¹ ;
- K₀ρ(S)K₀⁻¹ = −ρ(S) = ρ(WSW) ;
- K₀² = (u² − 1 + u⁻²)·I.

Donc K₀ρ(g)K₀⁻¹ = ±ρ(WgW) pour tout g, et P² = ρ(h)·K₀ρ(h)K₀⁻¹·K₀² = ±(u² − 1 + u⁻²)·ρ(E²), puisque E = hW.

**(b) Points fixes.**
- Par §1, ρ(E²) agit par u[y]_q ↦ u[E²y]_q.
- Le q-réel [ξ]_q d'un irrationnel quadratique est point fixe de (E²)_q. C'est le résultat de Leclere–Morier-Genoud, cité et **non revérifié** : vérification bibliographique à faire.
- Donc les points fixes de P² sont X± = u[ξ±]_q.
- P commute avec P², donc il permute ces deux points. En u = 1 il les fixe, donc il les fixe pour tout u, par continuité. Il en va de même pour M = P − I.
- Calculé (`check3_fixed.txt`) : les points fixes de P(u) coïncident à 15 chiffres avec u[ξ±]_q, évalué par les réduites, pour u = 0,95, 0,8 et 0,5.

**(c) Identité (démontré).**
- On a cr(x, y; X₊, X₋) = z(x)/z(y), avec z(y) = (y − X₊)/(y − X₋). M agit par z ↦ (μ₋/μ₊)·z.
- Donc x' = Mx ⟺ cr(x, x'; X₊, X₋) = κ_M := μ₊/μ₋.
- Le facteur u se simplifie (cr est invariant par Δ) : cr(x, x'; X₊, X₋) = cr_q(c, c'; ξ₊, ξ₋), le q-birapport d'Ovsienko prolongé aux points ξ± par [ξ±]_q := X±/u.
- On développe G = cr(x, Mx; ·) − cr(x, x'; ·) au premier ordre en y = x' autour de y = Mx. Comme Mx − x' = O(t²) :
  G₂ = ∂_y cr·(Mx − x')₂ = κ₀(ξ₋ − ξ₊)/((c' − ξ₊)(c' − ξ₋))·F₂/(A₂₁c + A₂₂).
- On utilise A₂₁c + A₂₂ = mN'/N et (c' − ξ₊)(c' − ξ₋) = Q_E(a,b)/(E₂₁b²). Enfin Q_E(Rf) = det R·Q_E(f) = Q_E(f), car R commute avec E et Q_E(v) = det(v, Ev). On obtient la formule du §0, point 5. ∎
- Calculé : G₀ et G₁ sont de l'ordre de 10⁻⁵⁶, et le rapport d₂/(Q_E·G₂) vaut ±4,5437653294540300966·10⁻⁵ sur 25 points tirés au hasard. Ce rapport est égal à m/(E₂₁κ₀(ξ₋ − ξ₊)) avec κ₀ ≈ 786,001 ; le signe ± est celui de la normalisation de N'.

## 5. Conséquences pour la non-annulation

**Reformulation (démontré).** Q_E(e,N) ≠ 0, car ξ est irrationnel. On a donc :

**d₂(c) = 0 ⟺ [h²]·cr_q(c, Rc; ξ₊, ξ₋) = [h²]·κ_M** (les ordres 0 et 1 coïncident toujours).

On peut écrire cette condition sous forme logarithmique, avec les termes de paires d'Ovsienko (B_i − B_j)/(x_i − x_j) − ½((A_i − A_j)/(x_i − x_j))², où (x₁, x₂, x₃, x₄) = (c, c', ξ₊, ξ₋). On obtient une relation affine explicite entre B(c) et B(c'), avec des coefficients ∝ N² et N'² : c'est l'équation du §3. **Ce n'est qu'une reformulation**, équivalente aux formules de W et B.

**Anti-invariance expliquée (démontré, modulo un point).**
- E fixe ξ±, commute avec R et a det −1.
- Le théorème 1.2 d'Ovsienko donne cr_q(Ec, Ec'; ξ±) = cr_{1/q}(c, c'; ξ±), donc G₂(Ec) = G₂(c), puisque κ_M(h) − κ_M(−h) est impair.
- Comme Q_E(Ef) = −Q_E(f), on retrouve d₂ brut(Ec) = −d₂ brut(c).
- Le point admis : la compatibilité du prolongement [ξ]_q avec l'action q ↦ 1/q.

**Négatif / limites.**
- La proposition 5.3 d'Ovsienko (cr_q n'est pas complet) ne donne rien directement : la question n'est pas de séparer des orbites. Il s'agit de savoir si un coefficient de cr_q(c, Rc; ξ±) atteint une valeur fixe le long d'une correspondance de Hecke R ∉ PSL₂(ℤ).
- Aucune minoration de |d₂| n'a été obtenue.
- **La non-annulation reste une conjecture.**

**Pistes (conjecture / à explorer).**
- Considérer ℓ(c) := [h²] log z_q(c), une sorte de « fonction hauteur » q-déformée attachée à la géodésique (ξ₋, ξ₊). Alors d₂ = 0 ⟺ ℓ(c) − ℓ(Rc) = λ_M : c'est un problème de cobord le long de R.
- K₀ joue le rôle d'une q-déformation de W qui préserve q. Peut-être est-ce l'action de Jouteur citée par Ovsienko : à vérifier.

**Nouveauté :** les énoncés 4–5 (le lien entre D_c, M et cr_q(c, c'; ξ±)) n'ont pas fait l'objet d'une vérification bibliographique. **Une vérification de la littérature est nécessaire** avant toute revendication.
