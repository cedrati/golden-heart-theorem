# Piste W : d₂(c) comme somme le long de la fraction continue

Agent W, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils importent `../C/lib.py` et `../C/jet2.py`.

Étiquettes :
- **démontré (preuve écrite)** : l'argument est donné ici, éventuellement avec une référence classique citée ;
- **calculé** : vérifié exactement par programme, dans les bornes indiquées ;
- **conjecture**.

## 0. En bref

1. **Formule exacte** de d₂(c), dérivée de la règle de cocycle y(gh) = y(g)h + g·y(h), sans aucun ajustement :
   - une différence de deux valeurs d'une fonction Ψ, qui est une somme alternée de termes locaux sur les quotients partiels ;
   - plus une forme quadratique explicite en (e, N) ;
   - plus un terme minuscule.

   Ψ est, à un polynôme près, N²·s₃(e, N), avec s₃ la somme de Dedekind–Apostol d'ordre 3.
   - Statut : démontré (preuve écrite).
   - Vérification exacte (calculé) : sur les 43 578 c du pkl, plus 1 694 c de 12 classes fertiles comparés aux jets.
2. **Minoration de |d₂|** : non obtenue. On a testé « un terme domine les autres », sans succès (négatif). Aucune structure de signe n'a été trouvée.
3. **Classes fertiles** : d₂ = 0 au sol par compensation exacte entre trois termes de taille comparable. Aucun terme ne s'annule seul, et cette compensation a exactement la même forme que les quasi-annulations des jumelles (|d₂| = 1680). La décomposition ne sépare donc pas les jumelles des classes fertiles.

## 1. Notations

- c = e/N, avec N > 0 ;
- g = (e, b; N, d) ∈ SL₂(ℤ), f = g·e₁ = (e, N), f⁺ = g·e₂ ;
- A = E − I, R = A/m ;
- f' = A·f/m = (e', N'), **non normalisé** : N' peut être négatif. Avec cette convention, d₂(Ex) = −d₂(x). Le pkl normalise c', mais |d₂| est le même ;
- y est le cocycle de C : y(S) = 0, y(T) = (½, 1; 1, ½). On pose Y(g) = y(g)·g⁻¹ et Z(g) = g⁻¹·y(g) ;
- pour X de trace nulle, Q_X(v) = det(v, Xv) ;
- φ(g) = Q_{Z(g)}(e₁).

## 2. Identité exacte

### Théorème W1 (démontré, preuve écrite ; calculé exactement)

Supposons det(E − I) = m², c'est-à-dire −tr E = m². C'est vrai pour les jumelles et pour toutes les classes testées. Alors :

  **d₂(c) = m·[Ψ(c') − Ψ(c)] + det(Y(h)·E f, f') + 2·det(f, f') − E₂₁/(N·N')**

avec la somme de fraction continue suivante. On écrit c = [a₀; a₁, …, aₙ], et on note x₀ = e, x₁ = N, x_{k+2} = x_k − a_k·x_{k+1} les restes d'Euclide (x_{n+1} = 1, x_{n+2} = 0). Alors :

  **Ψ(e/N) = Σ_{k=0}^{n} (−1)^k · a_k · [ (x_k² + x_k·x_{k+2} + x_{k+2}²)/3 − (5/6)·x_{k+1}² ]  −  Σ_{k<n} (−1)^k / (x_{k+1}·x_{k+2})**

  **= e³/(3N) − (5/6)·e·N + 40·N²·s₃(e, N)**, avec s₃(e, N) = Σ_{j=1}^{N−1} (j/N)·B̄₃(ej/N).

Pour les jumelles : Y(h) = (188198, −208858; 169579, −188198).

### Preuve

1. **Formule de jet.** On conjugue par e^{sS}, avec u = eˢ.
   - On a ρ̃ = g + s²·y(g) + O(s³) et K̃₀ = (1 + 2s²)·W, et ṽ_c = ρ̃(g)·(e₁ + s·e₂ − (s²/2)·e₁).
   - Le développement de det(M̃ṽ_c, ṽ_{c'}) donne, au terme en s² :
     d₂ = α + det(A·y(g)e₁, f') + det(A f, y(g')e₁) + det(y(h)W f, f') + 2·det(f, f'), avec α = det(A f⁺, f'⁺).
   - Le terme en s vaut det(A f⁺, f') + m = 0.
   - C'est la formule de C, refaite indépendamment. Le coefficient de s² est celui de (u − 1)², puisque D = O(s²).
2. **Réécriture des termes.** On utilise det A = m², donc R ∈ SL₂(ℚ).
   - det(A·Y(g)f, Rf) = m·det(Y(g)f, f) = −m·φ(g).
   - det(A f, Y(g')f') = m·φ(g').
   - α = m·t, avec R·g = g'·T^t, c'est-à-dire t = det(R f⁺, f'⁺).
   - Enfin y(h)W f = Y(h)·E f.
3. **Invariance de jauge.** Posons Ψ(c) := φ(g) − d/N.
   - Ψ ne dépend pas du choix de g, car φ(gT) = φ(g) + 1.
   - Un calcul direct donne t + d'/N' − d/N = −R₂₁·(bN − de)/(N N') = −R₂₁/(N N').
   - Ces trois points donnent l'identité du théorème.
4. **Équations fonctionnelles de Ψ.**
   - Par la règle Q_{Z(g₁g₂)}(v) = Q_{Z(g₁)}(g₂v) + Q_{Z(g₂)}(v), avec Z(T) = (−½, ½; 1, ½) et Q_{Z(T)} = x² + xy − y²/2, on obtient :
     - Ψ(e + aN, N) = Ψ(e, N) + [(e + aN)³ − e³]/(3N) − (5/6)·a·N² ;
     - Ψ(−N, e) = Ψ(e, N) + 1/(eN), parce que Z(S) = 0 et d/N − b/e = 1/(eN) ;
     - Ψ(−c) = −Ψ(c), par conjugaison par J = diag(1, −1), puisque y(JgJ) = J·y(g)·J sur T et sur S.
   - La récurrence d'Euclide donne alors exactement la somme sur les a_k, en partant de Ψ(0) = 0 (g = S).
   - La forme avec s₃ vérifie les mêmes équations, grâce à la réciprocité d'Apostol pour s₃ (Apostol 1950, résultat classique cité, non redémontré ici) : 4(eN³·s₃(e,N) + Ne³·s₃(N,e)) = −1/10 − (e⁴ + N⁴)/30 + e²N²/6. Elle prend aussi la valeur 0 en 0.
5. **Variante sur le mot de ρ.** Le long du mot de ρ (quotients alternés), φ(g) = Σ_j Q_{Z(T^{q_j})}(s_j), avec Q_{Z(T^q)}(x, y) = [(x + qy)³ − x³]/(3y) − (5/6)·q·y². C'est la fonction `phi` de `wlib.py`.

### Vérifications (calculé)

| Script | Ce qui est vérifié | Résultat |
| --- | --- | --- |
| `check2.py` | 43 578 c du pkl (jumelles, N ≤ 1000), en Fractions | 0 désaccord sur \|d₂\|, résultat toujours entier |
| `check4.py` | 1 694 c admissibles de 12 classes fertiles, N ≤ 25, contre le calcul direct par jets (`jet2`) | 0 désaccord |
| `check3.py` | Ψ (mot de ρ) = Ψ_cf (1 793 c) et Ψ = forme s₃ (259 c) | 0 échec |

Il ne s'agit pas d'une formule ajustée : aucun paramètre n'a été tiré des données.

## 3. Classes fertiles : où se fait la compensation

`fertile.py`, sortie dans `fertile.txt` :
- 109 classes fertiles d’écart a − b ≥ 20, N ≤ 40 ;
- les zéros de d₂ trouvés par la formule W1 sont des coïncidences : D_c ≡ 0 a été vérifié exactement au premier zéro de chaque classe, et c'est vrai dans tous les cas (calculé) ;
- 11 classes n’ont aucun zéro pour N ≤ 40.

### Renormalisation (`strip.py`, démontré par la même récurrence)

Le c' admissible a toujours un développement qui commence par le mot w : c'est le préfixe du point fixe ξ₊.
- Les k premiers termes locaux de Ψ(c') sont énormes (jusqu'à 10⁷), et ils compensent la forme quadratique Q = det(Y(h)Ef, f') + 2·det(f, f').
- On les regroupe en Q_red = Q + m·(termes du préfixe) − E₂₁/(NN').
- On obtient d₂ = T₁ + T₂ + T₃, avec T₁ = m·(−1)^k·Ψ(c'_k), T₂ = −m·Ψ(c) et T₃ = Q_red.

| Classe, c | k | T₁ | T₂ | T₃ | d₂ |
| --- | --- | --- | --- | --- | --- |
| fertile (1,4,8,3,5), 6/5 | 3 | −504,0 | 1 237,6 | −733,6 | **0** |
| fertile (1,5,3,8,4), 5/4 | 3 | −3 038 | 595 | 2 443 | **0** |
| fertile (2,2,5,5,5), 5/2 | 3 | −1 050 | −350 | 1 400 | **0** |
| fertile (2,2,5,5,5), −5/26 (c' = ∞) | 0 | 0 | −28 834,6 | 28 834,6 | **0** |
| fertile (1,1,1,2,1,2,1,2,6), 18/13 | 7 | −5 698 | 2 565,2 | 3 132,8 | **0** |
| jumelles, 17/15 | 3 | 205,3 | 17 248,9 | −15 774,3 | 1 680 |
| jumelles, −5/17 | 1 | −131 063 | −7 053,5 | 136 437 | −1 680 |
| jumelles, −73/181 | 0 | 1 276 | −588 472 | 585 516 | −1 680 |

### Mécanisme (calculé)

- Au sol, **aucun terme n'est nul**. L'annulation est une compensation exacte entre :
  - la queue de Dedekind–Apostol de c' (T₁),
  - celle de c (T₂),
  - la forme quadratique renormalisée (T₃).
- Ces trois termes sont de même ordre.
- Les jumelles présentent la même compensation, presque exacte, au niveau de 1680. La décomposition ne contient donc pas de terme qui « autorise » le zéro chez les fertiles et l'interdit chez les jumelles.
- Le cas c' = ∞ (−5/26) est particulier : T₁ = 0, et la compensation se fait entre −m·Ψ(c) et la forme quadratique seule.

## 4. Tentatives de minoration

**Domination (négatif, calculé).** `dominance.py`, N ≤ 150 : on cherche un terme Tᵢ qui domine les deux autres, |Tᵢ| > |Tⱼ| + |Tₖ|, ce qui forcerait d₂ ≠ 0.

| Classe | c admissibles | c avec un terme dominant | min \|d₂\|/max\|Tᵢ\| |
| --- | --- | --- | --- |
| (1,9,11,2,2) | 988 | 934 (94,5 %) | 10⁻³ |
| (1,2,2,11,9) | 1 022 | 834 (82 %) | 2,5·10⁻⁵ |

Les classes fertiles donnent 71 à 89 %. Aucune séparation n'est possible par ce critère.

**Structure arithmétique (calculé, élémentaire).**
- Le pgcd des coefficients de E − I vaut 2 et det(E − I) = 784, donc E − I = U·diag(2, 392)·V, avec U, V ∈ GL₂(ℤ).
- Modulo des formes quadratiques explicites, d₂ se ramène donc à une différence de type Hecke m·[±Ψ(y/196) − Ψ(y)], où y = V·c. La façon dont U et V se combinent avec Ψ n'a pas été écrite ni vérifiée.
- C'est l'analogue, pour s₃, de s(a, 196c) − s(196a, c) pour les sommes de Dedekind.
- **Piste (conjecture de méthode) :** une minoration passerait par la théorie des formes modulaires quantiques, avec le comportement de Ψ près des rationnels de petite hauteur. C'est cohérent avec les amas de petites valeurs repérés par C : près de R⁻¹∞ = −15/37, où N' → 0, et près de ξ₊.
- Il n'existe pas de réduction à une vérification finie : chaque intervalle fondamental de ⟨E⟩ contient des c de hauteur arbitraire, avec |d₂|/N non minoré.

**Conjecture (inchangée) :** |d₂(c)| ≥ 1680 pour tout c admissible des jumelles.

## 5. Fichiers

| Fichier | Rôle |
| --- | --- |
| `wlib.py` | `phi` (mot de ρ), `Psi_cf` (fraction continue), `d2_decomp`, `d2_closed`, `yof`, `Yh_matrix` |
| `psi.py` | Ψ contre s₃ |
| `check0.py`, `check1.py`, `check2.py`, `check3.py`, `check4.py` | vérifications |
| `fertile.py`, `fertile.txt` | zéros dans 109 classes fertiles ; `fertile.py` écrit aussi `fert_zeros.pkl` |
| `strip.py`, `show.py` | décomposition terme à terme |
| `dominance.py` | test de domination |
