# Piste S2 : recherche exhaustive de sols pour les jumelles, jusqu'à n ≤ 10¹¹

Agent S2, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils importent `../T`, `../K` et `../C`, et utilisent cypari2.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 1. Méthode

**(a) S₂₂(x, n) exact en O(log n)** (`s2lib.py`, puis `F2` dans `enum.c`). On utilise directement le lemme de l'agent P, qui est démontré : pour tout γ = (a b; c d) ∈ SL₂(ℤ), F₁(γ) = 30c|c|S₂₂(a, c) − 5c/6 + (a² + d²)/(2c). Le cocycle F se calcule par F(I) = 0, F(Sg) = S·F(g), et, pour T^k avec (a, c) la 1ʳᵉ colonne de g :
- F₀ += kF₁ + ak²/2 + ck(k² + 5)/6 ;
- F₁ += ka + ck²/2.

C'est une identité polynomiale en k, valable donc pour tout k ∈ ℤ. On décompose γ = (x, ·; n, x⁻¹) par Euclide **à quotient arrondi** (|reste| ≤ |c|/2, d'où O(log n) étapes ; le quotient par défaut donne des chaînes de longueur ~n). On en tire :
- I(x) = 36n⁴S₂₂(x, n) = (3n²·2F₁ + 5n³ − 3n(a² + d²))/5 ;
- 2εd₂ = 2F₁(γ_Y) − 2F₁(γ_{Y+m}) − 4n + [(a² + d²)_{Y+m} − (a² + d²)_Y + 4]/n.

Tout est en entiers exacts : int128 en C, avec |F| ≲ n³/6 < 10³⁴ pour n ≤ 10¹¹.
- **Démontré** : la correction découle du lemme de P.
- **Calculé** : I rapide = I brut sur 9 647 couples (x, n) ; lemme vérifié sur 3 000 matrices aléatoires (c de signe quelconque) ; C contre Python exact sur 900 couples avec n ≤ 10¹¹ ; 0 échec partout.

**(b) Énumération exhaustive des (n, Y) d'une classe** (`enum.c`, `s2classes.py`).
- (n, Y) est dans la classe K ⟺ la forme [n, 2mY − t, ·], de contenu g, est dans K. Les couples (n, Y) avec n ≤ N sont alors en bijection avec les représentations primitives n/g = f(x, y), où f = [A, B, C] ∈ K avec A > 0, modulo le groupe {±Mᵏ} des automorphes propres. Ici M est construit sur l'unité (t₀, u₀) avec t₀² − D u₀² = 4 (PARI `quadunit`, mise au carré si elle est de norme −1).
- On en tire Y ≡ m⁻¹(b + t)/2 (mod n), où b = g·B″ et B″ est le coefficient médian de f∘γ, γ de 1ʳᵉ colonne (x, y).
- **Démontré (preuve écrite, ci-dessous)** : le domaine {y ≥ 0, 2Ax + By > 0, (t₀ − Bu₀)y < 2Au₀x} contient exactement un représentant par orbite.
  - *Preuve.* On écrit f = A·L₁L₂, avec L_i = x − θ_i y et θ₁ < θ₂. La condition 2Ax + By > 0 choisit le signe (L₁, L₂ > 0). M multiplie ρ = L₁/L₂ par ε², puisque M(1, 0) a y = Au₀ > 0.
  - y ≥ 0 ⟺ ρ ≥ 1, car L₁ − L₂ = (√D/A)y.
  - L'ordonnée de M⁻¹(x, y) est négative ⟺ ρ < ε².
  - Donc chaque orbite a un unique point avec 1 ≤ ρ < ε². ∎
- Les bornes de boucle sont calculées en flottant avec une marge de ±2 ; l'appartenance est ensuite décidée par des tests entiers exacts. Comme chez F, on garde seulement les couples avec pgcd(n, m) = 1 et n ≡ 0, ±1 (mod 5). Cette seconde condition est nécessaire pour avoir d₂ = 0 (démontré par F).
- Coût : environ √N·ε lignes plus N/√D points. 10¹¹ prend 23 min par classe.

**(c) Certification** (`cert.py`). On cherche c = e/N avec |det(Ef, f)| = m·n (PARI `qfbsolve`, toutes les orbites). On garde ceux dont le couple (n, Y), calculé comme chez l'agent T, coïncide. Puis on teste exactement D_c ≡ 0 (C/lib.py) et Σ(B) = u·J(A) (K).

## 2. Validation (calculé)

- **Accord avec la méthode brute de F** (`ref_enum.py`), couple par couple (`validate.sh`), pour n ≤ 200 000 :

| Classe | Couples (n, Y) | Accord |
| --- | --- | --- |
| Jumelles | 1 036 | identiques |
| Miroir | 1 036 | identiques |
| (2,2,5,5,5) | 113 | identiques |
| (1,4,8,3,5) | 1 024 | identiques |
| (1,1,1,2,1,2,1,2,6) | 1 044 | identiques |
| (1,27,27) | 1 029 | identiques |

  Les zéros sont exactement ceux de F : (5, 4) ; (29, 7) ; 85, 811, 99 371, 115 051 ; les 40 sols de (1,27,27).
- **(1,1,1,7,9)** : 285 couples identiques à la référence pour n ≤ 60 000. Le zéro n = 56 281, Y = 50 152 est certifié : c = 161/128 et c = −529/4823, avec D_c ≡ 0.
- **Indépendance du domaine** : deux formes différentes de la classe des jumelles, (119, 600, −535) et (560, 590, −119), donnent les mêmes 516 842 triplets (n, Y, d₂) pour n ≤ 10⁸.

## 3. Résultats

- **Calculé : aucune sol pour les jumelles ni pour leur miroir avec n ≤ 10¹¹.** Chaque classe compte 1 033 536 536 représentations primitives. On en écarte 516 768 649 où pgcd(n, 28) > 1, ce qui laisse **516 767 887 couples admissibles par classe : 0 zéro de d₂**.

| Décade de n | 10² | 10³ | 10⁴ | 10⁵ | 10⁶ | 10⁷ | 10⁸ | 10⁹ | 10¹⁰ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Couples | 9 | 40 | 468 | 4 651 | 46 547 | 465 127 | 4,65·10⁶ | 4,65·10⁷ | 4,65·10⁸ |
| min \|d₂\| | 1 680 | 8 160 | 4 800 | 1 680 | 1 680 | 1 680 | 1 680 | 1 680 | 1 680 |

- Le rapport min r = |d₂|/(2n − 2/n) descend jusqu'à 8,5·10⁻⁹ (n = 99 314 843 899, d₂ = −1 680). Le miroir a des statistiques identiques.
- **Calculé : structure en « niveaux ».** Sur les 5,2·10⁸ couples, d₂ est toujours un entier divisible par 240. Les petites valeurs de k = d₂/240 forment un ensemble discret de niveaux, chacun atteint de nombreuses fois :
  - **jumelles** : ±7, ±20, ±34, ±48, ±50, ±57, ±63, … (6 078 couples avec |k| < 2 000). **Le niveau 0 n'apparaît jamais, et on a toujours |d₂| ≥ 1 680.** De plus, k mod 7 est fixé par n mod 7, et le niveau 0 mod 7 est permis ;
  - classes fertiles (n ≤ 10⁹) :
    - (1,1,1,2,1,2,1,2,6) : niveaux 0, ±2, ±5, ±7, … ;
    - (2,2,5,5,5) : niveaux 0 et ±28 seulement, pour |k| ≤ 40 ;
    - (1,27,27) : niveau 0 seul.
- **Calculé et certifié : la « cousine » (2,2,5,5,5) a d'autres sols que n = 5**, ce qui corrige F §3 (« accident de petit n »).
  - On trouve 407 zéros pour n ≤ 10⁹ ; le premier après 5 est n = 235 195, juste au-delà de la borne de F.
  - La sol (235 195, 139 439) est certifiée : c = 4195/1706 et c = −275/1458, avec D_c ≡ 0 et Σ(B) = u·J(A) exactement.
  - De même, (1,4,8,3,5) a 87 zéros pour n ≤ 10⁹. La sol (659 315, 499 329) est certifiée : c = 146/257, avec D_c ≡ 0.
  - (1,1,1,2,1,2,1,2,6) a 236 zéros et (1,27,27) en a 2 637 (n ≤ 10⁹).
- **Conjecture S2.** Pour les jumelles, |d₂| ≥ 1 680 pour tout couple (n, Y) admissible : 0 ne fait pas partie des niveaux. Dans les classes fertiles, le niveau 0 est atteint de plus en plus souvent : environ ×3 par décade pour (1,1,1,2,1,2,1,2,6). Le contraste avec les jumelles est donc net.

**Limites de complétude.**

> **Mise à jour (30/12/2026).** Ces deux limites sont levées par l'agent CP ([`CP/REPORT.md`](../CP/REPORT.md)), par des preuves écrites, pour m = 28 : tout couple admissible des jumelles est dans la classe T (théorème 3), et pgcd(n, 28) = 1 toujours (théorème 2). Les couples énumérés par S2 sont donc exactement les couples admissibles avec n ≤ 10¹¹. Seul le fait qu'aucune orbite n'est comptée deux fois repose encore sur un calcul (l'unité fondamentale de l'ordre de discriminant 153 665) ; cela n'affecte pas l'absence de zéro. Le texte ci-dessous est l'état d'origine.

- « Toute sol des jumelles a son (n, Y) dans la classe T des jumelles » est calculé (agent T), pas démontré.
- La restriction pgcd(n, m) = 1 est une convention de F : elle est toujours observée, mais pas démontrée.

## Résumé (8 lignes)

1. (Démontré) S₂₂(x, n), donc d₂, se calcule exactement en O(log n) avec le cocycle F du lemme de P et un Euclide à quotient arrondi (en entiers, int128).
2. (Démontré) Les (n, Y) d'une classe correspondent aux représentations primitives par une forme de la classe dans le domaine fondamental {y ≥ 0, 2Ax + By > 0, (t₀ − Bu₀)y < 2Au₀x} : l'énumération est exhaustive et exacte.
3. (Calculé) Validation : accord couple par couple avec F pour n ≤ 2·10⁵ sur 6 classes, tous les sols connus sont retrouvés ((1,1,1,7,9) à n = 56 281, certifié D_c ≡ 0), et deux domaines différents donnent le même résultat.
4. (Calculé) Jumelles et miroir : **0 sol pour n ≤ 10¹¹**, sur 516 767 887 couples admissibles par classe ; min r = 8,5·10⁻⁹.
5. (Calculé) d₂ est toujours divisible par 240 ; ses petites valeurs forment des niveaux discrets (±7, ±20, ±34, … en unités de 240) ; **|d₂| ≥ 1 680 partout pour les jumelles**.
6. (Calculé et certifié) (2,2,5,5,5) a d'autres sols que n = 5, à commencer par n = 235 195 (D_c ≡ 0 et Σ = uJ vérifiés) : 407 zéros pour n ≤ 10⁹, ce qui corrige F.
7. (Calculé) Toutes les classes fertiles ont le niveau 0, atteint de plus en plus souvent ; les jumelles ne l'ont jamais.
8. (Conjecture) Le niveau 0 est absent pour les jumelles (|d₂| ≥ 1 680) ; c'est sur la structure des niveaux qu'une preuve devrait porter.

Fichiers :
- programmes : `s2lib.py`, `s2classes.py`, `enum.c` (→ `enum`), `run_big.sh`, `validate.sh`, `ref_enum.py`, `cert.py` ;
- sorties : `big_*_100000000000.out` (jumelles et miroir), `big_*_1000000000.out` (classes fertiles), `small_*.txt` (tous les couples avec |d₂| < 480 000), `samp_*.txt` (échantillons), `val_*.txt`, `ref_*.txt`, `cert_*.txt`, `verif_grand_n.txt`.
