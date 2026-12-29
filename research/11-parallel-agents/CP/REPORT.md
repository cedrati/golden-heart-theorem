# Piste CP : preuves de H1 et H2 (complétude de S2)

Agent CP, 29/12/2026. Rien n'est commité. Scripts dans ce dossier : `cplib.py`, `cp1_check.py` … `cp6_misc.py` (ils importent `../T`, `../K`, `../C`).
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. Notations

- E ∈ GL₂(ℤ), det E = −1, tr E = −m². On pose A = E − I : det A = m², tr A = t = −m² − 2, D = t² − 4m² = m⁴ + 4.
- q_E(v) = det(v, Ev) = det(v, Av) = [c, d − a, −b], de contenu g. Pour P ∈ GL₂(ℤ), q_E∘P = det P · q_{P⁻¹EP}. Une matrice de trace −m² est **déterminée par sa forme**.
- c = e/N ↔ f = (e, N) primitif. f est **admissible** si Af = mF′ avec F′ primitif (c′ ↔ ±F′).
- On pose **n = det(F′, f)** (signé) et on définit **Y mod |n|** par f ≡ Y·F′ (mod n). Enfin R = mY² − tY + m.
- Formes utilisées :
  - φ(n, Y) = [−mn, 2mY − t, −R/n] ;
  - φ_T(n, Y) = [n, 2mY − t, mR/n] (la forme de T, F et S2).

**Lemme 0 (démontré ; calculé).** (|n|, Y) coïncide avec le couple de T : n = B₂₁, Y = σB₁₁.
- *Preuve.* B e₁ = g_{c′}⁻¹ f et g_{c′} = [σF′ | h′], donc f = B₁₁σF′ + B₂₁h′.
- Contrôle : 88 933 c admissibles (1 309 classes, N ≤ 40) et 8 400 c de très grand n : 0 écart.

## 1. La forme de E dans la base (F′, h) (démontré, preuve écrite)

**Proposition 1.** Soit h = (f − YF′)/n ∈ ℤ². Alors (F′, h) est une base directe de ℤ², et **q_E∘[F′ | h] = φ(n, Y)**. En particulier **n | R sans hypothèse sur pgcd(m, n)**, ce qui renforce T1(ii).

*Preuve.*
- On a det(F′, h) = det(F′, f)/n = 1.
- Par Cayley–Hamilton (A² = tA − m²), AF′ = A²f/m = tF′ − mf.
- D'où q(f) = det(f, mF′) = −mn, q(F′) = det(F′, tF′ − mf) = −mn, et la forme polaire vaut b(f, F′) = det(f, AF′) + det(F′, Af) = −tn.
- On substitue f = YF′ + nh : on obtient q(xF′ + yh) = −mn x² + (2mY − t)xy − (R/n)y². Comme q est entière, n | R. ∎

Vérifié exactement sur tous les c ci-dessus (calculé).

## 2. H2 : pgcd(n, m) = 1

**Théorème 2 (démontré, preuve écrite).** Pour tout c admissible :
- (i) aucun premier impair p | m ne divise n ;
- (ii) si m est pair : **n impair ⟺ g pair**. Si g est impair, alors n ≡ 2 (mod 4).

*Preuve.*
- f = YF′ + nh est primitif, donc pgcd(Y, n) = 1.
- (i) Si p | (m, n) avec p impair, alors 0 ≡ R ≡ −tY ≡ 2Y (mod p), donc p | Y : contradiction.
- (ii) Supposons m pair et 2 | n. Alors Y est impair et R ≡ 2Y + m(Y² + 1) + m²Y ≡ 2 (mod 4). Donc n ≡ 2 (mod 4) et R/n est impair : le contenu de φ(n, Y), égal à g (Prop. 1), est impair.
- Réciproquement, si n est impair, les trois coefficients −mn, 2mY − t et R/n sont pairs. ∎

**Conséquence.** Jumelles et miroir (m = 28, g = 2) : **pgcd(n, 28) = 1 toujours** (démontré). L'exclusion faite par S2 et F est donc sans perte.

**Contre-exemple au cas général (calculé).** H2 est fausse pour m pair et g impair. Sur 571 mots, 16 856 c ont tous n ≡ 2 (mod 4), dont les 44 classes de contenu 1 de m = 28. Il ne faut donc pas appliquer le filtre pgcd(n, m) = 1 à ces classes.

## 3. H1, sens direct : la classe T ne dépend que de E

**Théorème 3 (démontré, preuve écrite).** On suppose v₂(m) ≠ 1, ou g impair. Alors, pour tout c admissible, φ_T(|n|, Y) est dans **une même classe propre** T(E), de contenu fixe. C'est le cas de m = 28, donc des jumelles, avec T = [−560, 590, 119].

*Preuve.*
- **Étape 1 (identité).** La Prop. 1 donne **φ_T(n, Y)(x, −y) = −q_E(xF′ + myh)/m**.
  - On peut prendre n > 0 : f ↦ Ef envoie (n, Y) sur (−n, Y).
  - Comme q_E∘E = −q_E, on obtient φ_T(n, Y) = (1/m)·q_E∘[EF′ | −mEh].
  - Les colonnes [EF′ | −mEh] forment une base directe (det = m) du réseau E·Λ_f, où Λ_f = ℤF′ + mℤ².
- **Étape 2 (droite fixe).** On a A − tI = E⁻¹ + I, donc **(E + I)F′ = −mEf**, et ce vecteur est m fois un vecteur primitif.
  - p impair : E + I ≢ 0 (mod p), car sa trace est ≡ 2. Le noyau de E + I mod p^v est donc cyclique d'ordre p^v, et F′ en est un générateur.
  - p = 2 et E + I ≢ 0 (mod 2) : même argument. Pour m pair, cela équivaut à g impair.
  - p = 2 et E + I = 2M (g pair) : on écrit M = P·diag(1, 2^{2v−2})·Q. La primitivité impose QF′ = (2^{v−1}·impair, impair). Si v ≥ 2, la droite de F′ mod 2^v est donc fixe : ⟨Q⁻¹(2^{v−1}, 1)⟩.
- **Conclusion.** Λ_f = Λ ne dépend pas de c, donc φ_T(n, Y) ~ (1/m)·q_E sur EΛ (base directe). ∎

**Calculé.**
- 1 309 classes, N ≤ 40 : une seule clé T par classe, sauf exactement dans le cas exclu (m ≡ 2 mod 4, g pair). Là, 102 mots sur 104 ont **3 classes T** (les 3 droites mod 2).
- La règle de F, « une classe T par mot », n'a été vérifiée que pour m = 28. **Elle est fausse pour m ≡ 2 (mod 4)** : une énumération façon S2 y raterait des c.
- Jumelles, miroir, (2,2,5,5,5) et (1,1,1,2,1,2,1,2,6) : 2 100 c aléatoires par classe, |n| jusqu'à 3·10²², une seule droite F′ mod 28, clé T constante, 0 échec.

## 4. H1, réciproque et fibres

**Proposition 4 (démontré, preuve écrite).**
- (a) **Réalisation.** On suppose n ≠ 0, pgcd(n, m) = 1, n | R et φ(n, Y) ~⁺ q_E. Alors (n, Y) provient d'un c admissible.
  - *Construction.* On prend P ∈ SL₂(ℤ) avec q_E∘P = φ(n, Y). La matrice P⁻¹EP est l'unique matrice de trace −m² de forme φ(n, Y) : (t + 1 − mY, R/n ; −mn, mY + 1).
  - Elle vérifie (P⁻¹EP − I)(Y, n)ᵀ = (m, 0)ᵀ.
  - f = P(Y, n)ᵀ est primitif, car pgcd(Y, n) | pgcd(m, n) = 1.
- (b) **Lemme Z.** Si pgcd(n, m) = 1, la classe de φ(−n, Y) est une fonction de la classe de Φ = φ_T(n, Y).
  - On pose Z_Φ = ((t − B)/2, −C ; a, (t + B)/2) pour Φ = [a, B, C]. Alors Z_{Φ∘γ} = γ⁻¹Z_Φγ.
  - On a {v : Z_Φv ∈ mℤ²} = mℤ ⊕ ℤ, et φ(−n, Y)(x, y) = Φ(mx, y)/m.
- (c) **Conséquence.** Tout couple (n, Y) énuméré par S2 (pgcd(n, 28) = 1, classe T) vient d'un c admissible. En effet, φ(−n, Y) ~ φ(−n₀, Y₀) ~ q_E, puis on applique (a) et E.
  - Avec §3, les 516 767 887 couples de S2 sont **exactement** les couples admissibles avec n ≤ 10¹¹.
- (d) **Fibres.**
  - f₁ et f₂ ont le même (n, Y) signé ⟺ f₂ = γf₁ avec γ ∈ SL₂(ℤ), γE = Eγ. La raison : P₂P₁⁻¹ ∈ Aut⁺(q_E), qui est le centralisateur de E, puisque la forme et la trace déterminent la matrice.
  - E envoie (n, Y) sur (−n, Y), et −I fixe (n, Y).
  - Calculé : λ est l'unité fondamentale de l'ordre de disc 153 665, donc C_{GL₂ℤ}(E) = ⟨±E⟩.
  - **Donc (|n|, Y) ↔ orbites de ⟨±E⟩ est une bijection** (démontré, modulo ce calcul d'unité). Comme d₂(c) = ε·G(|n|, Y), |d₂| est constant sur les orbites. Avec le domaine fondamental de S2 (démontré par S2), aucune orbite n'est manquée ni comptée deux fois.

Contrôles calculés :
- m = 28, n ≤ 30 000 (6 835 couples) : clé φ_T ↔ clé φ est une **bijection 44 ↔ 44**, et chaque clé φ est de contenu 2 ;
- les 11 245 couples S2 des jumelles (samp et small) et ceux de 3 autres classes vérifient φ(−n, Y) ~ q_E : 0 échec ;
- l'équivariance de Z a été testée sur 701 formes : 0 échec.

## 5. Filtre mod 5 (démontré, preuve écrite)

- I(x) = 36n⁴S₂₂(x, n) = Σ_{j mod n} (6r² − 6rn + n²)(6s² − 6sn + n²), avec r = j et s = xj mod n. C'est un **entier** ; l'égalité est vérifiée en exact pour n < 60.
- Le d₂ de K/P donne : d₂ = 0 ⟺ 5(I(b) − I(a)) = 12|n|(n² − 1).
- **Donc 5 | n(n² − 1), soit n ≡ 0, ±1 (mod 5), est nécessaire.** C'est le filtre de S2.

## Résumé (8 lignes)

1. (Démontré) Dans la base directe (F′, h), q_E vaut φ(n, Y) = [−mn, 2mY − t, −R/n]. Donc n | R toujours, sans hypothèse sur pgcd(m, n).
2. (Démontré) H2 : p impair | m ⇒ p ∤ n ; pour m pair, n impair ⟺ g pair. Jumelles et miroir (g = 2) : pgcd(n, 28) = 1.
3. (Calculé) H2 est fausse si m est pair et g impair : n ≡ 2 (mod 4) partout (571 mots, dont les 44 classes de contenu 1 de m = 28).
4. (Démontré) H1 ⇒ : φ_T(|n|, Y) = (1/m)·q_E sur un réseau fixe EΛ, car F′ mod m est sur une droite fixe. La classe T ne dépend que de E dès que v₂(m) ≠ 1 ou g impair (m = 28 : oui).
5. (Calculé) Le cas exclu est réel : pour m ≡ 2 (mod 4) et g pair, 3 classes T par mot (102 sur 104). F n'a vérifié « 1 classe T » que pour m = 28.
6. (Démontré) Réciproque : pour pgcd(n, m) = 1, la classe φ_T détermine la classe φ (lemme Z), et φ ~ q_E se réalise par un c explicite. Les couples de S2 sont donc exactement les couples admissibles.
7. (Démontré, plus le calcul de l'unité) Les c de même (|n|, Y) forment une seule orbite de ⟨±E⟩ = C(E), et |d₂| y est constant : aucune orbite n'est manquée.
8. (Démontré) Le filtre n ≡ 0, ±1 (mod 5) est nécessaire (I ∈ ℤ explicite). La complétude de S2 (0 sol pour n ≤ 10¹¹) ne repose donc plus que sur des résultats démontrés et sur le calcul.
