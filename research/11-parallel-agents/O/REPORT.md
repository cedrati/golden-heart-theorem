# Piste O : structure des points minimaux (jumelles (1,9,11,2,2), m = 28)

Étiquettes : **démontré (preuve écrite)**, **calculé** (vérifié par programme, dans les bornes indiquées), **conjecture**.
Scripts dans ce dossier (chemins relatifs, ils importent `../C`).
Notations : f = (e,N) avec c = e/N, A = E − I, f' = Af/m le partenaire, t = det(f, f0).

## 0. Méthode (exigences de l'audit)

- **d₂ rapide** : `fastd2.py` reprend la formule par cocycle de `../C/d2formula.py`, en entiers, avec y(T^q) = (q²/2, q(q²+5)/6 ; q, q²/2).
  - Contre d2form : identique (avec le signe) sur 1 500 points tirés au hasard.
  - Contre le pkl de C : identique en valeur absolue sur les 43 578 points (`check_fast.txt`). Le pkl a une autre convention de signe.
  - Vitesse : environ 100 fois plus rapide que d2form.
- **Normalisation** : c = e/N toujours avec N > 0 et pgcd(e,N) = 1. L'action de E est suivie de cette normalisation (fonction `act`).
- **Orbites bien définies** (démontré) :
  - A commute avec E et det E = −1. Si Af ≡ 0 (mod m) et pgcd(Af) = m, alors A(Ef) = E(Af) ; c'est encore ≡ 0 (mod m) et de pgcd m, car E est unimodulaire.
  - Même argument pour E⁻¹. Donc E et E⁻¹ envoient l'ensemble admissible dans lui-même.
  - Calculé en plus : 150/150 sur 4 classes (`checks2.txt`).
- **Représentant canonique** :
  - c'est le point de l'orbite qui minimise la clé lexicographique (h, N, e), avec h = max(|e|, N) ;
  - la clé n'a pas d'égalités : deux points distincts d'une orbite n'ont jamais la même clé ;
  - le minimum existe, car h → ∞ dans les deux sens le long d'une orbite hyperbolique ;
  - en pratique, un pas multiplie h par environ 784 ; on teste 3 pas dans chaque sens (`scan.py`, `is_canon`).
- **Énumération complète et dédupliquée** :
  - on parcourt **tous** les c admissibles avec N ≤ X et |e| ≤ X, et on garde ceux qui sont leur propre représentant ;
  - toute orbite de représentant de hauteur ≤ X est donc comptée exactement une fois ;
  - ce n'est pas une fenêtre de fractions ;
  - X = 10 000 : **2 167 600 orbites**.
- **Invariant entier trivial** (démontré) : n(c) = det(f, f') = Q_E(f)/m, avec Q_E(f) = det(f, Ef). On a |n(Ec)| = |n(c)|, car det(Ef, E²f) = −det(f, Ef).

## 1. (a) Nombre d'orbites minimales (`count.py` → `count.txt`, calculé)

- Sur les 2 167 600 orbites de hauteur ≤ 10⁴ : **aucun zéro, et min |d₂| = 1680**.
- Petits niveaux |d₂|/240 (niveau : nombre d'orbites) : 7:17, 20:13, 34:15, 48:6, 57:21, 63:1, 98:16, 99:28, …
- Nombre d'orbites avec |d₂| = 1680, selon la hauteur X :

| X | 1000 | 2000 | 3000 | 5000 | 7500 | 10000 |
|---|---|---|---|---|---|---|
| orbites | 9 | 10 | 10 | 11 | 13 | 17 |

- Les 17 représentants sont : −5/17, 17/15, −43/219, −97/397, 491/453, −237/733, 743/677, 947/857, −263/967, 1695/1517, −1199/4911, 6115/5641, −1249/6369, −2721/8417, −2839/8779, −1887/9619, −2363/9675.
- Leurs n = Q/m vont de 149 à 4,6·10⁸. Le niveau d₂ n'est donc **pas** contrôlé par la forme quadratique de E.
- **Croissance (calculé)** : de nouvelles orbites à 1680 apparaissent jusqu'au bout, avec une croissance entre log X et X. Cela va contre la finitude, mais ne la réfute pas.
- **Conjecture** : il y a une infinité d'orbites de niveau 1680.
- Autres mesures (calculé) :
  - min |d₂|/h décroît : 1,74, puis 0,99, 0,34, 0,17 ;
  - la médiane de |d₂|/h² est stable, environ 256 ;
  - F = d₂/N² n'est pas une fonction de x = e/N : à N fixé, le nombre de changements de signe double quand N double, et F explose près des rationnels de petit dénominateur (`shapeF.py`).

## 2. (b) Une deuxième structure : la loi parabolique

Soit c0 = a/b admissible, et P = P_{c0} = (1+ab, −a² ; b², 1−ab) la parabolique primitive qui fixe c0 : Pf = f + det(f, f0)·f0.

- **Lemme (démontré)** : P_{c0} préserve l'ensemble admissible, et le partenaire de Pc est P_{c0'}c'.
  - Preuve : A P A⁻¹ x = x + det(x, f0')·f0', puisque det A = m² et Af0 = m f0'. C'est une matrice de SL₂(ℤ) car f0' est entier et primitif.
  - Donc A P f / m = P_{c0'} f', qui est entier et primitif.
- **Loi (calculé, conjecture en général)** : pour tout k ∈ ℤ,

  **d₂(P^k c) = d₂(c) + d₂(c0)·k t·(k t + β), avec β = ℓ_{c0}(f) une forme linéaire en f telle que ℓ_{c0}(f0) = 2**

  (signe : celui de d2form).
  - Ce qui a été testé :
    - 200 c × k ∈ {0,…,4} pour 4 c0 des jumelles (`parab_k.py`) ;
    - 40 c × 4 valeurs de k pour 12 c0 aléatoires dans chacune des 4 classes, jumelles comprises (`checks2.txt`) ;
    - linéarité de β exacte sur 200 points (`betalin.py`).
  - Aucun échec.
  - Au niveau polynomial, je n'ai pas de formule générale. Mais voir le cas fertile plus bas.
- **Conséquence dans les classes fertiles (calculé)** : si d₂(c0) = 0, alors P_{c0} est une **symétrie exacte** de d₂, avec en plus **D_{Pc}(u) = ±D_c(u)** au niveau du polynôme.
  - Vérifié sur 10 polynômes complets pour 2 classes (`parab_D.py`).
  - Vérifié pour **tous** les zéros trouvés (10/10, 25/25, 3/3) dans (2,2,5,5,5), (1,3,8,3,6) et (1,4,8,3,5) (`checks2.txt`).
  - Témoin : sur toutes les petites fractions c0 qui ne sont pas des zéros, aucune P_{c0}^k ne préserve |d₂| (`parab2.py`).
  - Exemple : les zéros de (2,2,5,5,5) forment des progressions f + j·140·(5,2), soit P_{5/2}^j.
  - **Conjecture** : une coïncidence c0 engendre la symétrie parabolique P_{c0}. Le groupe de symétrie passe alors de ⟨E⟩ à ⟨E, P_{c0}⟩. Chez les jumelles, seuls ±E^k ont été trouvés.
- **Involution ι (calculé)** :
  - on écrit β = det(f, w0)/14, ce qui définit w0 = ι(c0) avec det(f0, w0) = 28 = m ;
  - pour les niveaux 7, 20, 34, 98, w0 est entier, admissible, et ι(ι(c0)) = ±c0 ;
  - de plus ι(Ec) = ±Eι(c) sur les cas testés ;
  - ι **apparie les orbites** : niveau 1680 ↔ niveau 4800 (7 ↔ 20) et niveau 34 ↔ niveau 98. Toutes les images de hauteur ≤ 10⁴ tombent dans le bon niveau (`iota_levels.txt`). Exemples : 17/15 ↔ 65/59, −5/17 ↔ −1/9, −43/219 ↔ −165/841 ;
  - pour les niveaux 48 et 57, w0 n'est pas entier (dénominateurs 12 et 19) ;
  - ι relie donc les orbites minimales à **un autre** niveau, pas entre elles.

## 3. Résultats négatifs (calculé)

- Le partenaire c' n'est **jamais** admissible : 3000/3000 (`partner.py`). L'application c → c' ne relie pas les orbites.
- « Réflexions de Vieta » : à partir de la loi, σ_{c0}(c) = P^{−β/t}c aurait exactement le même d₂ que c quand t | β. **Aucun cas** sur toutes les paires (c, c0) des niveaux ≤ 34, avec les images par E^{±1} (`vieta.py`, sortie vide). Aucun lien interne entre les orbites à 1680.
- d₂ n'est pas une fonction affine de (n(c), n(w0), B(f0, w0)) (`wrel.py`).
- Les valeurs β·d₂(c0) donnent une matrice de rang 2 en (c, c0). C'est trivial, puisque β est linéaire en f.

## 4. (c) Classes fertiles, même méthode, X = 1500 (`scan_gen.py`, `gen_*.log`, calculé)

| classe | orbites | pgcd | orbites d₂ = 0 | plus petits niveaux |d₂|/pgcd |
|---|---|---|---|---|
| (1,3,8,3,6), m = 27 | 50 601 | 240 | 25 | 1 (79 orbites), 6, 7, … |
| (1,4,8,3,5), m = 28 | 48 740 | 240 | 3 | 2 (16 orbites), 9, … |
| (2,2,5,5,5), m = 28 | 48 752 | 48 | 10 | 51, 119, … |
| jumelles, m = 28 | 48 827 | 240 | 0 | 7 (9 orbites), 20, … |

- Chez les fertiles, les zéros sont nombreux. Chaque P_{zéro} les préserve (vu en §2).
  - Je n'ai pas vérifié que **tous** les zéros sont dans une seule orbite de ⟨E, P⟩ : c'est ouvert.
- Chez les jumelles, rien de tel jusqu'à X = 10⁴.

## Fichiers

- Code : `fastd2.py`, `common.py`, `scan.py`, `scan_gen.py`, `count.py`, `parab*.py`, `betalin.py`, `wmap.py`, `iota_levels.py`, `vieta.py`, `checks2.py`, `shapeF.py`, `partner.py`.
- Sorties : `count.txt`, `checks2.txt`, `iota_levels.txt`, `check_fast.txt`, `gen_*.log`.
- Données : `scan_10000_{0,2}.pkl`, qui contiennent toutes les orbites de hauteur ≤ 10⁴ et leur |d₂|. Ces deux fichiers (31 Mo chacun) ne sont pas dans le dépôt : `scan.py` les recrée.
