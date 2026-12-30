# Piste W2 : le cœur du niveau 0 du témoin (1,1,1,2,1,2,1,2,6), et son analogue pour les jumelles

Agent W2, 30/12/2026. Rien n'est commité et aucun fichier existant n'a été modifié. Tout est dans `W2/`.

Étiquettes : **démontré** (preuve écrite), **calculé**, **conjecture**.

Notations :
- *X* = E_{n,Y} (CP/PU), γ = (Y b; n d), *r* et *U* comme dans PU ;
- une pompe est une conjugaison *X* ↦ *G X G*⁻¹, avec *G* ∈ SL₂ℤ de trace 34 ;
- τ = tr(*XG*) ; κ = tr(*GXG*⁻¹*X*⁻¹).

Outils : `w2lib.py` (passage c ↔ (n, Y), validé sur 934 points contre `d2form` de C, 0 écart).

## Q1 : les zéros du témoin

- **Calculé (`q1*.py`).** 236 zéros pour n ≤ 10⁹. Ils ont tous r ∈ {26, 30}, c'est-à-dire n ≡ ±1 (mod 14).
  - Ce n'est pas une obstruction : pour les jumelles, la loi mod 7 de LV impose r ∈ {6, 22, 34, 50}, et ces quatre valeurs sont atteintes.
- **Calculé.** 182 zéros sur 236 portent une pompe neutre de bloc (7,1,2,1).
  - Elle est bilatérale, et d₂ reste constant pour j = 0, …, 3. Par le théorème C de PU, elle est donc neutre pour tout j (**démontré + calcul fini**).
- **Calculé, négatif.** La réduction de PU (ôter des sous-mots littéraux) ne fait descendre que 3 zéros sur 236. Le niveau 0 n'est pas une réunion d'un petit nombre de familles : on trouve 233 cœurs jusqu'à 10⁹.

### Le plus petit cœur (calculé)

- **Données du cœur.**
  - (n, Y) = (85, 24), cf(24/85) = [0; 3, 1, 1, 5, 2], cf(52/85) = [0; 1, 1, 1, 1, 2, 1, 4].
  - γ = (24 11; 85 39), r = 30, U = (28 30; 0 28).
- **Deux pompes neutres de trace 34 dont 85 est le minimum de n :**
  - *G_b* = (38733 −10943; 136976 −38699). La suite des n est … 378 698 069, 214 789, **85**, 130 714 949, 1,5·10¹¹, …, et le niveau vaut 0 pour j ∈ [−4, 5].
    - Pour j ≥ 1, les mots sont H A^j C B^{j−1} T, avec H = (0,3,1,1,6,2), A = (1,2,1,7), C = (1,2,1,4), B = (7,1,2,1), T = (7,1,1,1,2,1,2,1,4).
  - *G_a* = (121 −47; 224 −87), sur un autre représentant de 85. La suite est … 132 982 891, 115 051, **85**, 811, 1 149 931, 1,3·10⁹, …, toujours au niveau 0.
  - Ensemble, ces deux orbites portent 8 des 236 zéros.
- **Invariants de la paire (X, G) pour ces pompes :** τ = 44, κ = −1 788 302.
  - Le déterminant de Gram de (2X + 784I, G − 17I) vaut −447 076 = −2²·7²·2281, qui est < 0.
  - Les axes de X et de G sont donc **disjoints**, et n_j > 0 pour tout j : le cœur est un vrai minimum.
- **Calculé.** Les 568 pompes neutres trouvées dans le témoin (sur les 1 500 premiers couples) ont toutes des axes disjoints. Les plus fréquentes ont τ = 44 (et −26 700 pour G⁻¹).

## Q2 : l'analogue pour les jumelles

- **Calculé (`q2a`, `q2e`).** Les pompes « serrées » des jumelles (bloc (1,1,10,1)) ont τ = −44 (ou −26 612), et κ = 557 426.
  - Le déterminant de Gram vaut +139 356 = 2²·3²·7²·79 : les **axes se coupent**.
  - Alors n_j change de signe au cœur, et d₂ aussi. Exemples : la famille de niveau 34 passe par 9 265 (−34), 529 (−34), 36 431 (+34) ; celle de niveau 7 a pour cœur 149.
- **L'analogue exact du cœur 85 n'existe pas (calculé, `q2b`, `q2d`).**
  - Aucune matrice X de la classe des jumelles (ni du miroir) n'admet de G entière de trace 34 et de déterminant 1 avec tr(XG) = 44.
  - Le test porte sur les 8 cycles primitifs de trace 34, avec |x| ≤ 5·10⁷, et les comptes sont stables en la borne.
  - Réciproquement, aucune matrice du témoin n'admet τ = −44.
  - La paire (X, G) du témoin n'est donc pas réalisable entière dans la classe des jumelles. L'obstruction porte sur la paire elle-même, en amont de la formule de d₂. r, U et T^{r/28} ne sont pas en cause : r prend les mêmes valeurs et il est constant le long des pompes.
- **Lecture arithmétique (calculé, PARI).**
  - Cl(ℚ(√153665)) = ℤ/22 × ℤ/2. Le témoin est dans la classe (4, 1), les jumelles dans (14, 1), et leur rapport est (10, 0).
  - (10, 0) est la classe des premiers 181, 269 et 401, et celle de 𝔭₅𝔭₇.
  - Les premiers des invariants de pompe ont des classes qui sont, au signe près, les carrés des classes : 2281 est dans ±(8, 0) = ±2·(4, 1) pour le témoin, et 79 dans ±(6, 0) = ±2·(14, 1) pour les jumelles.
  - Une preuve (un plongement du réseau ⟨X₀, H⟩ avec condition de classe) n'est **pas écrite** : c'est une **conjecture W2a**.
- **Négatif (calculé, `q2f`, `q2g`).** Les jumelles ont aussi des pompes neutres à axes disjoints (102 sur 808), mais éloignées (|τ| ≥ 10⁷).
  - Leurs 96 cœurs ont min |k| = 7.
  - Dans (1,4,8,3,5), un zéro porte une pompe à axes sécants.
  - La dichotomie sécant/disjoint n'est donc **pas** un critère de stérilité.

## Q3 : le conjugateur rationnel

- **Calculé (`q3a`).** Les P entiers avec P E_w = E_t P forment un réseau de base (10, −1, 4, 7), (−6, −11, −25, 21).
  - La forme det P = 74x² + 187xy − 401y² a pour discriminant 153 665.
  - min |det P| = 35 = 5·7, atteint par P = (46 7; 41 7). Les premiers |det| premiers à 14 sont 181, 269 et 401 (par exemple P = (−22 37; 59 −91)).
- **Démontré.** Si pgcd(det P, 28) = 1, alors f ↦ Pf/contenu envoie les points admissibles du témoin sur des points admissibles des jumelles.
  - *Preuve.* On a (E_t − I)h·g = mPf′ et g premier à m, donc 28 divise (E_t − I)h. Le contenu de (E_t − I)h/m divise m (car adj(E − I)(E − I) = m²) et il divise det P, donc il vaut 1.
  - Vérifié sur 36 645 points sur 36 645. Avec det P = 35 ou 74, aucune image n'est admissible (calculé).
- **Calculé, négatif.** Les 13 sols du témoin de hauteur N ≤ 1500 ont des images de niveau non nul, sans proportionnalité.
  - Exemple : 85 ↦ (15385, 2489), de niveau 344 (P de det 181), −1310 (det 269), −14973 (det 401).
  - d₂ n'est pas transporté : il dépend du mot (ρ), pas seulement de E.
- **Calculé.** Dans le cadre de E_w, la pompe G_a s'écrit G = (−395 623; −272 429), avec tr(E_w G) = 44.
  - P G P⁻¹ n'est entière pour aucun des 3 720 P testés (|x|, |y| ≤ 30) ; le plus petit dénominateur est 5.
  - C'est cohérent avec Q2 : les dénominateurs de P portent l'obstruction de classe.

## Bilan

Il y a une obstruction précise, mais seulement calculée : le cœur du témoin (une paire X, G de traces (−784, 34, 44), axes disjoints) n'existe pas dans la classe des jumelles, pour une raison de classe d'idéaux (rapport (10, 0)). Elle n'empêche pas d'autres configurations, puisque les jumelles ont des pompes disjointes « lointaines » dont les cœurs restent de niveau ≠ 0. **Aucun candidat contre-exemple n'apparaît**, et 0 ∉ L reste ouvert.
