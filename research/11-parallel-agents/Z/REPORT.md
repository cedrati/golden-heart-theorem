# Piste Z : la parabolique d'un zéro, et ce qu'elle donne pour les jumelles

Agent Z, 29/12/2026. Rien n'est commité. Scripts dans ce dossier (ils importent `../C`, `../O`).
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Notations : G0 = ρ(g0), G0' = ρ(g0'), avec g0·∞ = c0 et g0'·∞ = c0' (mots fixés), w = K0⁻¹e2 ∝ (1, −δ), T_k = ρ(T^k).
On pose N := G0'⁻¹ M G0 = (n11, n12 ; n21, n22) et Λ := n11 − n22 − δ·n12.
Pour un c admissible : a = G0⁻¹v_c, b = G0'⁻¹v_{c'}.
D_k := det(M ρ(P^k) v_c, ρ(P'^k) v_{c'}), avec les mêmes mots que D_c. Les vrais D_{P^k c} en diffèrent par ±u^j.

## 1. Formule fermée de la loi parabolique (pour tout c0, sans hypothèse)

**Théorème Z1 (démontré, preuve écrite ; calculé : `lam_identity.py`, 6 couples c0 × 3 valeurs de k, jumelles et (2,2,5,5,5)).**

(i) n21 = −D_{c0}.

(ii) δ·Λ = D_{c0}(u) − (1 + δ²)·D_{c0}(1/u).

(iii) D_k = D_c + u^{−k}[k]·Λ·a2·b2 + D_{c0}·( u^k[k](a1b2 + a2b1) + [k]²a2b2 + (u^{2k} − 1)a1b1 ).

*Preuve.*
- **(iii)** On a ρ(P^k) = G0 T_k G0⁻¹ et ρ(P'^k) = G0' T_k G0'⁻¹, avec det = 1. Donc D_k = det(T_k⁻¹ N T_k a, b).
  - Calcul direct, avec T_k = (p, q ; 0, 1/p), p = u^k, q = [k] :
    T_k⁻¹ N T_k − N = ( −pq·n21 , (q/p)·Λ − q²·n21 ; (p² − 1)·n21 , pq·n21 ).
  - Pour le coin, on utilise p⁻² − 1 = −qδ/p.
  - En développant det(X a, b) avec (i), on obtient (iii).
- **(i)** On a N e1 = G0'⁻¹ M v_{c0}. Sa 2ᵉ coordonnée vaut det(v_{c0'}, M v_{c0}) = −D_{c0}.
- **(ii)** On utilise Mirror.lean, qui est vérifié en Lean.
  - Rappels : v_{E c0} = H G0 w avec H = ρ(h)K0 ; H commute avec M ; det H = −(1 + δ²) ; D_{E c0}(u) = −D_{c0}(1/u).
  - Donc det(M G0 w, G0' w) = D_{c0}(1/u)/(1 + δ²).
  - Par ailleurs, ce déterminant vaut det(N w, w) = (−δΛ − n21)/(1 + δ²)².
  - On conclut avec (i). ∎

**Corollaire Z2 (démontré, preuve écrite).** Notons d_j le coefficient de (u − 1)^j dans D_{c0}, avec les mots fixés.
- Dans (ii), le numérateur est O(ε³) ; donc Λ = O(ε²), avec Λ₂ = d2 + d3.
- À u = 1 : a2 = det(f0, f), b2 = det(f0', f') (on a a2·b2 = ±t²), a1 = det(f, g0e2), b1 = det(f', g0'e2).
- On obtient la loi :

  **d2(P^k c) = d2(c) + d2(c0)·k²·a2b2 + k·σ, avec σ = a2b2·(d2(c0) + d3(c0)) + (a1b2 + a2b1)·d2(c0).**

- Quand d2(c0) ≠ 0, cela **démontre** la linéarité de β observée par O : σ = d2(c0)·t·β, avec β affine-linéaire en f.
- Calculé : `sigma_fast.py` donne 23/23 couples (c0, c) conformes, pour k = 1, 2, −1, 3, dans les jumelles, (2,2,5,5,5) et (1,3,8,3,6).
  - Une première version, avec ±t² au lieu de a2b2, échouait sur 9 cas pour une question de signe des normalisations. Elle est corrigée.

## 2. Quelle hypothèse faut-il ?

**Théorème Z3 (démontré, preuve écrite).** Les trois énoncés suivants sont équivalents :
- (a) D_{c0} ≡ 0 (c0 est un sol de coïncidence) ;
- (b) M ρ(P_{c0}) = ρ(P_{c0'}) M ;
- (c) N commute avec T_1, c'est-à-dire n21 = 0 et Λ = 0.

Dans ce cas, D_{P^k c} = ±u^j D_c pour tout c admissible et tout k ∈ ℤ. En particulier σ = 0 et |d2| est invariant par P_{c0}.

*Preuve.*
- (a) ⇒ (c) : on a n21 = 0 par (i), puis Λ = 0 par (ii).
- (c) ⇒ (b) : immédiat.
- (b) ⇒ (a) : M v_{c0} est vecteur propre de ρ(P') pour u. Il est donc ∝ v_{c0'}.
- Ensuite, D_k = D_c par (iii).
- Interprétation : M envoie les deux droites propres de ρ(P) (pour u et u⁻¹), qui sont v_{c0} et G0w, sur celles de ρ(P'). La seconde relation est la première appliquée au point E·c0. ∎

**Hypothèse d2(c0) = 0 seule (démontré).** Alors σ = ±d3(c0)·t².
- d3(c0) est alors indépendant des mots, au signe près : changer de mot ajoute j·d2 à d3.
- Donc P_{c0} préserve d2 ⇔ d3(c0) = 0. Avec d3(c0) ≠ 0, d2 est **affine** en k le long de l'orbite parabolique. Ce n'est plus une symétrie.

**Calculé (`zeros_vs_soils.py`)** : dans les 166 classes fertiles (a − b ≤ 34, m ≥ 3, hauteur ≤ 120), on trouve **3 059 zéros de d2, et tous ont D ≡ 0**.
- Même résultat avec a − b ≤ 20 et hauteur ≤ 150 : 57 831 sur 57 831 (classes m = 1, 2 comprises).
- Aucun exemple « d2 = 0 mais D ≢ 0 » n'a été trouvé, donc le cas d3 ≠ 0 n'a pas pu être testé.
- **Conjecture** : d2(c) = 0 ⇒ D_c ≡ 0.

## 3. Jumelles : conséquences d'un zéro hypothétique c0 (aucune contradiction obtenue)

- **(a) Si c0 est un sol** (démontré) :
  - par dna_iff, cela revient exactement à « la classe donne des coïncidences ». On ne contourne donc pas le problème ouvert, on le reformule ;
  - reformulation : il existe γ = g0'g0⁻¹ ∈ SL₂(ℤ) avec γc0 = c0', et M = ρ(γ)·(x + y·ρ(P_{c0})), avec x, y ∈ ℚ(u) ;
  - conséquence nécessaire : det M = n11·n22 dans ℤ[u^±], avec n11(1) = n22(1) = ±m.
- **Test de cette condition (calculé, `detM_factor.py`, `detM_pm1.py`)** : chez les jumelles, det M = F·F̄, où F est irréductible de degré 26, F̄ est son miroir, et F(1) = F(−1) = 28.
  - C'est exactement la même forme que dans les classes fertiles (2,2,5,5,5), (1,4,8,3,5) et (1,3,8,3,6).
  - **Résultat négatif : pas d'obstruction.**
  - Restent les conditions « ker M(ζ) = v_{c0}(ζ) aux racines ζ de F » (modulo l) : c'est le type de critère déjà franchi par les jumelles dans classes.tsv.
- **(b) Si d2(c0) = 0 avec D_{c0} ≢ 0** (démontré) :
  - si d3(c0) ≠ 0, P n'est pas une symétrie et d2 est affine le long des orbites de P. Pas de contradiction ;
  - si d3(c0) = 0, on retombe sur la symétrie.
- **Un sol rendrait infini le niveau 1680** (démontré, sous l'hypothèse d'un sol) : chaque niveau |d2| serait réunion d'orbites de ⟨E, P_{c0}⟩. Cela est compatible avec la conjecture d'O : il y a une infinité d'orbites à 1680.
  - Ce n'est pas vérifiable sous 10⁴ : P^k c a une hauteur ≳ |t|·H(c0) > 10⁴.

## Bilan
- Démontré : Z1, Z2, Z3. La symétrie parabolique d'un sol est un théorème (preuve écrite, pas encore en Lean ; elle s'appuie sur Mirror.lean). La linéarité de β est démontrée.
- Calculé : tous les zéros de d2 des classes fertiles testées sont des sols.
- Pas de contradiction pour les jumelles. L'existence d'un sol y équivaut à la fertilité de la classe, et la condition de factorisation de det M est satisfaite.
