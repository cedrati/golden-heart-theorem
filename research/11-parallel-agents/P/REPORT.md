# Piste P : preuve des formules κ₂ de l'agent K

Agent P, 29/12/2026. Rien n'est commité. Fichiers du dossier :
- `plib.py` : bibliothèque exacte (Fractions) ;
- `verify.py` : vérifications E1–E9, toutes OK ;
- `threeterm.py` : contrôle de la relation à 3 termes et du lemme (K) ;
- `expand.py` : calcul de γ₂(T) ;
- `recip_fit*.py` : résultat négatif du §5.

Étiquettes utilisées : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. Énoncé

**Théorème (démontré, preuve écrite).** Soit γ = (a b; c d) ∈ SL₂(ℤ) avec c ≠ 0. On pose Σ(γ) = ρ(γ)₁₀ et J(γ) = tr ρ(γT) − u·tr ρ(γ). Alors :

  κ₂(Σ(γ)) = 60|c|·S₂₂(a,c) − 11/3 + 2/c²
  κ₂(J(γ)) = 60|c|·S₂₂(a,c) + 1/3 − 2/c²

Conséquences :
- κ₂(J) − κ₂(Σ) = 4 − 4/c² ;
- avec l'identité de K, d₂ = (n/2)(κ₂Σ_B − κ₂J_A), on obtient **d₂ = ε[30n²(S₂₂(b,n) − S₂₂(a,n)) − 2|n| + 2/|n|]**. Cette formule est désormais démontrée, modulo les étapes déjà démontrées par K.

## 1. Réduction (démontré, preuve écrite)

**(a) ρ est un morphisme de SL₂(ℤ).** On a ρ(S)² = −1. La matrice M = ρ(ST) a trace 1 et déterminant 1, donc M² = M − 1 et M³ = −1 = ρ(S)². Or ⟨S, T | S⁴, S² = (ST)³⟩ est une présentation de SL₂(ℤ). [E1, E2a]

**(b) Simplification de J.** Écrivons ρ(γ) = (p q; r s) et Δ = u − u⁻¹. Alors J = r − Δ·s, c'est-à-dire :
- Σ = e₁ᵀρ(γ)e₀ ;
- J = e₁ᵀρ(γ)w, avec w = (1, −Δ)ᵀ.

Les vecteurs e₀ et w sont propres pour ρ(T), de valeurs propres u et u⁻¹. Le covecteur e₁ᵀ est propre à gauche. Donc γ ↦ T^jγT^k et γ ↦ −γ ne changent Σ et J que d'une unité ±u^m, et κ₂ n'en dépend pas. Par conséquent, κ₂ ne dépend que de |c| et de a mod c. Le résultat final le confirme : d disparaît.

**(c) Conjugaison qui tue l'ordre 1.** On pose u = eˣ, Z = S (comme matrice) et R(x) = exp(xZ), la rotation d'angle x. Soit ρ̃(γ) = R ρ(γ) R⁻¹.
- R commute avec S, donc ρ̃(S) = S **exactement**.
- Le calcul `expand.py` donne ρ̃(T) = T + x²·γ₂(T) + O(x³), avec γ₂(T) = (1/2 1; 1 1/2).
- Par multiplicativité, ρ̃(γ) = γ + x²γ₂(γ) + O(x³) pour tout γ, où γ₂(gh) = γ₂(g)h + gγ₂(h) et γ₂(S) = 0.

Remarque : le premier ordre de la déformation est un cobord, ρ ≈ e^{−xZ}γe^{xZ}. L'ordre 2 est la classe d'Eisenstein de poids 4, qui engendre H¹(SL₂ℤ, sl₂) ≅ ℚ.

**(d) Développements.** On pose F(γ) = γ₂(γ)e₀ ∈ ℚ². On a e₁ᵀR⁻¹ = (−sin x, cos x), Re₀ = (cos x, sin x) et Rw = (1 + 3x²/2, −x) + O(x³). Il vient :

  Σ = c + (d − a)x + (F₁ − b − c)x² + O(x³)    [E2]
  J = c − (a + d)x + (b + c + F₁)x² + O(x³)     [E3]

On utilise κ₂ = 2P₂/P₀ − (P₁/P₀)² et bc = ad − 1. On obtient :
- κ₂(Σ) = [2cF₁ + 2 − 2c² − a² − d²]/c² ;
- κ₂(J) = [2cF₁ − 2 + 2c² − a² − d²]/c².

**Le théorème équivaut donc au lemme suivant [E5] :**

  **F₁(γ) = Φ₁(γ) := 30c|c|·S₂₂(a,c) − 5c/6 + (a² + d²)/(2c)**  (c ≠ 0), et Φ₁(±T^k) := b.

## 2. Preuve du lemme F₁ = Φ₁ (démontré, preuve écrite)

**Règles de récurrence.** Par la règle de cocycle, F(Sg) = S·F(g) et F(Tg) = γ₂(T)ge₀ + T·F(g). Avec (a, c) la première colonne de g, cela donne :
- F₁(Tg) = F₁(g) + a + c/2 ;
- F₀(Tg) = F₀(g) + F₁(g) + a/2 + c ;
- F₀(g) = F₁(Sg).

**Récurrence.** On pose Φ(g) := (Φ₁(Sg), Φ₁(g)) et H = {g : F(g) = Φ(g)}.
- I ∈ H [E9].
- H est stable par S, parce que Φ₁ est impaire : Φ₁(−g) = −Φ₁(g).
- H est stable par T^{±1} pourvu que :
  - **(P)** Φ₁(Tg) = Φ₁(g) + a + c/2. C'est vrai car S₂₂ est 1-périodique et ((a + c)² − a²)/(2c) = a + c/2.
  - **(K)** Φ₁(STg) = Φ₁(Sg) + Φ₁(g) + a/2 + c.

Comme S et T engendrent SL₂(ℤ), H = SL₂(ℤ).

**Réduction de (K).** On a STg = (−c, −d; a + c, b + d) et Sg = (−c, −d; a, b).
- Les termes en 5/6 se compensent.
- La partie quadratique vaut Q = c²/(2(a+c)) − c²/(2a) − a²/(2c) − 1/(2ac(a+c)) : les termes en b et d disparaissent grâce à ad − bc = 1 [E6].
- On utilise S₂₂(c, ·) = S₂₂(a, ·) mod (a+c) ; S₂₂ est pair et invariant par a ↦ a⁻¹.

Pour x + y + z = 0, avec x, y, z non nuls et premiers entre eux, (K) devient la **relation à 3 termes symétrique** :

  Σ_cyc x|x|·S₂₂(y, |x|) = ((x² + y² + z²)²/4 + 1) / (60xyz)   [E6b]

Par symétrie et par x ↦ −x, il suffit de traiter le cas x = p > 0, y = q > 0, z = −n avec n = p + q :

  **n²S₂₂(p,n) − p²S₂₂(q,p) − q²S₂₂(p,q) = ((p² + pq + q²)² + 1) / (60pqn)**.

Les cas dégénérés c = 0, a = 0 et a + c = 0 ont été vérifiés symboliquement en le paramètre libre [E8].

**Preuve de la relation à 3 termes (Fourier + fractions partielles).**

On part de B̄₂(x) = Σ_{ν≠0} e(νx)/(2π²ν²), série absolument convergente. On en tire :

  S₂₂(a,c) = (c/4π⁴) Σ_{N + am ≡ 0 (c), N, m ≠ 0} 1/(N²m²).

Sur ℤ² ∋ (m, k), on introduit les formes A = m, C = k, E = k − m et B = nk − pm = pE + qC. Les bijections (m,k) ↔ (m,B), (k,B), (E,B) donnent :
- Σ_{A,B≠0} 1/(A²B²) = 4π⁴S₂₂(p,n)/n ;
- Σ_{C,B≠0} 1/(C²B²) = 4π⁴S₂₂(q,p)/p ;
- Σ_{E,B≠0} 1/(E²B²) = 4π⁴S₂₂(p,q)/q.

On a l'identité ponctuelle [E7], obtenue en élevant au carré 1/(AC) = (n/A − p/C)/B et ses deux analogues, puis en combinant avec les poids (q, −n, p) pour tuer les termes croisés :

  n³/(A²B²) − p³/(C²B²) − q³/(E²B²) = q/(A²C²) + p/(A²E²) − n/(C²E²).

On la somme sur l'ensemble des points où A, B, C, E sont tous non nuls ; les six séries convergent absolument.
- Deux formes distinctes ne s'annulent simultanément qu'en 0, donc on passe des sommes complètes à cet ensemble en retirant des droites. Ces droites contribuent ζ(4)-multiple (Σ_{t≠0} t⁻⁴ = π⁴/45).
- Les sommes complètes du membre de droite valent π⁴/9 chacune, de coefficient total q + p − n = 0.

Le bilan des droites donne exactement 4·((p² + pq + q²)² + 1)/(60pqn) [E7b]. ∎

Méthode classique : celle de la preuve de Rademacher de la réciprocité de Dedekind par sommes de réseau. Cf. Rademacher–Grosswald, *Dedekind Sums* (Carus 16, 1972) ; voir aussi Hall–Wilson–Zagier, Acta Arith. 73 (1995) et Beck–Chavez arXiv:1008.0038 pour les réciprocités générales B̄_mB̄_n. Ces références ne sont pas utilisées dans la preuve, qui est autonome.

## 3. Vérifications exactes (calculé)

Toutes les identités intermédiaires ont été vérifiées en exact (Fractions/sympy) :
- **E2–E4** : 6 657 matrices, avec |c| ≤ 40, |a| ≤ 45 et trois représentants γT^k chacune. Cela couvre ρ par Euclide = ρ par mot, les deux développements, et les formules κ₂ de K. 0 échec.
- **Lemme F₁ = Φ₁** : 5 664 matrices, y compris c < 0. 0 échec.
- **(K)** : 26 448 matrices. 0 échec.
- **Relation à 3 termes** : 2 171 couples (p, q < 60). 0 échec.
- **E5–E8** : identités symboliques. OK.

## 4. Formalisation Lean : ce qu'il faudrait (non écrit)

1. **ρ comme morphisme** SL₂(ℤ) → SL₂(ℤ[u^{±1}]). Le dépôt a `rep` sur le groupe libre ; il manque la factorisation par les relations, ou bien on travaille directement sur les mots.
2. **Remplacer les séries** : la déformation et la rotation e^{xZ} se remplacent par l'anneau ℚ[x]/(x³), avec u ↦ 1 + x + x²/2 et R = (1 −x; x 1) tronqué. C'est purement algébrique (`ring`). On définit F par récurrence sur les mots. Le lemme d'unicité est une récurrence sur les mots S, T, T⁻¹.
3. **Φ₁** : définie via S₂₂ comme `Finset.sum` sur `ZMod c` de B̄₂ rationnel. Il faut la périodicité, la parité et l'invariance a ↦ a⁻¹ de S₂₂ (réindexation de sommes finies, facile).
4. **Relation à 3 termes : le point dur.**
   - La preuve de Fourier exige des séries doubles absolument sommables. C'est faisable avec `HasSum` / `tsum` de Mathlib et ζ(2), ζ(4), qui sont dans Mathlib (`hasSum_zeta_two`, `hasSum_zeta_four`), mais c'est lourd.
   - Alternative : une preuve purement finie par sommes de partie entière, à trouver ; ou admettre la relation (axiome) au début.
5. **κ₂ comme fonctionnelle** sur ℤ[u^{±1}] : κ₂ = (P″ + P′)/P − (P′/P)² en u = 1, ou via les moments Σk·p_k et Σk²·p_k. Il faut aussi son invariance par unités.

## 5. Résultat négatif (calculé)

Il n'existe **pas** de réciprocité à 2 termes pour a^k·S₂₂(c,a) + c^k·S₂₂(a,c), k = 1, 2, 3, égale à un polynôme de Laurent en a, c de degrés −3 à 4 (`recip_fit*.py`).

Explication : la fraction partielle à 2 formes laisse un terme croisé Σ 1/(ℓ₁ℓ₂ℓ₃²). Il ne disparaît que dans la combinaison à 3 termes. C'est pourquoi la preuve passe par (K), c'est-à-dire par la relation (ST)³ = −1, et non par la seule relation S.
