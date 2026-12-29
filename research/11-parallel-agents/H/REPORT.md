# Piste H : distance de Farey des sols à la bande, et droites de couche 1 traitées exactement

Agent H, 29/12/2026. Rien n'est commité. Scripts dans ce dossier ; ils importent `../G` (bande), `../C` (D_c exact), `../O` (d₂ rapide).
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. Définitions

- **Bande** : l'ensemble 𝔅 des sommets des triangles de Farey traversés par l'axe de E (agent G). Il est E-stable, et fini modulo E.
- **Distance** d(x) := distance dans le graphe de Farey (arêtes : |det| = 1) de x à 𝔅. La **couche k** est {d = k}.
- **Calcul exact de d(x)** (démontré, `farey.py`) :
  - le bord de la réunion des triangles traversés est fait d'arêtes de Farey (P,Q), une par triangle ;
  - si x ∉ 𝔅, une seule arête de bord (P,Q) sépare x de l'axe. Un chemin de Farey ne traverse pas une arête de Farey, donc d(x) = min(d(x,P), d(x,Q)) ;
  - d(x,P) se calcule en envoyant P sur ∞. Une géodésique de ∞ à y passe par ⌊y⌋ ou ⌈y⌉ (échelle de Beardon–Hockman–Short), d'où une récursion exacte ;
  - contrôle contre un BFS : 801 fractions, 0 désaccord (`test_dist.py`).
- **Attention** : dans `G/soil_dist.tsv`, la valeur « 2 » signifie en fait « ≥ 2 » (`G/dist.py` renvoie 2 dès que d > 1). Plusieurs de ces sols sont à distance 3, 4 ou 5.

## 1. Le lemme qui rend chaque droite finie

Paramétrage : pour P ∈ 𝔅 et g₀ tel que det(g₀, f_P) = 1, les voisins de Farey de P sont exactement les **f(j) = g₀ + j·f_P**, j ∈ ℤ. La couche 1 est la réunion de ces droites, privée des sommets de 𝔅.

**Lemme H1 (démontré, preuve écrite).** Soit f_P primitif quelconque, **pas forcément admissible**. On pose γ = pgcd(A f_P), s = (m / pgcd(m, γ))², h′ = A f_P/γ et s′ = s γ²/m² ∈ ℤ.
- A·P_P^s·A⁻¹ = P_{h′}^{s′}.
- Donc P_P^s préserve l'ensemble admissible, et le partenaire de P_P^s c est P_{h′}^{s′} c′.
- Sur la droite, P_P^s envoie f(j) sur f(j + s). L'admissibilité ne dépend donc que de j mod s.

*Preuve.* On a P x = x + s·det(x, f_P)·f_P et det A = m². Donc A P A⁻¹ y = y + (s/m²)·det(y, A f_P)·A f_P = y + s′·det(y, h′)·h′. ∎

**Lemme H2 (démontré, preuve écrite).** Soit c admissible. Alors k ↦ d₂(P_P^{sk} c) vaut ±Q(k), avec Q un polynôme de degré ≤ 3. En particulier, d₂² est un polynôme de degré ≤ 6 en k.

*Preuve.*
- On écrit P_P^s = g₀ T^s g₀⁻¹ et l'autre parabolique g₀′ T^{s′} g₀′⁻¹.
- Comme ρ(T^n) − u^{−n} I a son image dans ℤ[u^±]·e₁, on a ρ(g₀T^n g₀⁻¹) v = u^{−n} v + α_n(v)·v_P, avec α_n = (u^n − u^{−n}) x₁ + [n] x₂.
- Avec n = sk et n′ = s′k :
  D(k) = u^{−n−n′} D_c + u^{−n} α′_{n′} C₁ + u^{−n′} α_n C₂ + α_n α′_{n′} D̃, où D̃ = det(M v_P, v_{h′}).
- On a D̃(1) = det(A f_P, h′) = 0, donc D̃ = O(ε). Aussi D_c = O(ε²) (fait 2 de C).
- Le coefficient de ε^j de u^{±n} est un polynôme en n de degré ≤ j. Celui de α_n est de degré ≤ j + 1.
- Le coefficient de ε² de D(k) est donc un polynôme en k de degré ≤ 3.
- Un changement de mots multiplie D par ±u^i, ce qui ne change d₂ qu'au signe près, puisque D = O(ε²). ∎

**Conséquences.**
- Démontré : pour chaque P, les zéros de d₂ sur toute la droite de ses voisins sont les racines entières d'au plus s polynômes explicites, un par classe admissible j mod s.
- Calculé : on les obtient par interpolation (7 points) et factorisation exacte dans ℤ[k] avec python-flint. Chaque polynôme est recontrôlé sur 3 points de plus (`lines.py`).
- Calculé : le d₂ signé de `fastd2` est exactement **cubique**, et non quadratique, quand P n'est pas admissible (s ≠ s′). Le coefficient dominant vaut 70 273 840 = m·s³/3 sur les cas testés (`degcheck.py`, 40 points). La loi quadratique de V est le cas s = s′ = 1.

## 2. Tâche 1 : distance minimale d'un sol, pour les 166 classes fertiles

Une ligne du tableau de calcul par classe se trouve dans `census01.txt`.

| distance minimale d'un sol | classes | statut |
| --- | --- | --- |
| 0 | 124 | exact (122 ici, plus m = 1, 2 où d₂ ≡ 0, vus par G) |
| 1 | 20 | **exact** : couches 0 et 1 traitées en entier par H2 |
| 2 | 16 | **exact** : ≥ 2 démontré par le calcul des couches 0 et 1 ; un sol à distance 2 trouvé (`layer2_K30_*.txt`) |
| ≥ 2, avec un sol trouvé à 3 | 2 : (1,1,1,7,9), (1,2,1,6,3,2,2) | ≥ 2 exact ; meilleur sol trouvé à distance 3 |
| ≥ 2, avec un sol trouvé à 4 | 3 : (1,1,2,1,6,3,3), (1,1,2,3,4,1,5), (1,1,3,3,6,1,2) | m = 24 |
| ≥ 2, avec un sol trouvé à 5 | 1 : (1,1,5,1,4,3,2) | m = 24 |

Pour les 6 dernières classes, la recherche des sols va jusqu'à la hauteur 3000 (`soils_H3000_six.txt`).

**Réponse à la question « toujours ≤ 2 ? » : non (calculé).**
- Pour les 6 classes du bas, il n'y a **aucun zéro de d₂ à distance 2 dont le sommet intermédiaire de couche 1 a un paramètre k ≤ 30**. C'est un calcul exact sur des droites entières.
- Les meilleurs sols connus de ces classes sont à distance 3, 4 ou 5.
- Ce n'est pas encore une preuve que la distance vaut 3 ou plus, car k > 30 n'est pas exclu.
- Asymétrie miroir : (1,1,1,9,7) est à distance 2 (avec k = 4), alors que son miroir (1,1,1,7,9) n'a rien à distance 2 avec k ≤ 30.
- Le partenaire ne rapproche pas ces sols de la bande : min max(d(c), d(c′)) vaut 3 à 5 (`partnerdist.py`).

**Calculé, sans exception.** Tous les zéros de d₂ rencontrés à distance ≤ 1 (toutes les classes), à distance 2 (k ≤ 30) et dans les recherches par hauteur sont des sols (D_c ≡ 0 exact). C'est cohérent avec la conjecture de Z.

## 3. Tâche 2 : quels voisins comptent

On écrit un sol de couche 1 sous la forme c = b + k·p : p est le pivot dans 𝔅, (p, b) l'arête de bord qui sépare c, et k = |det(c, b)| ≥ 1.

- **Couche 1, 20 classes (calculé, exact et complet)** : k_min ∈ {1, 2, 3, 4, 5}, toujours **k < max(w)** (20/20).
  - Le nombre de sols de couche 1 est fini modulo E : 1 ou 2 par classe, ou un peu moins si deux d'entre eux sont des E-translatés.
  - Le pivot a un éventail de 2 à 4 triangles. Voir `d1params.txt`.
- **Couche 2, 16 classes (calculé)** : le paramètre k du sommet intermédiaire x₁ = Q + kP vaut au minimum de 1 à 4, toujours ≤ max(w).
  - Le second paramètre, |det(c, P)|, va jusqu'à 9. Il est traité exactement par H2, puisque toute la droite des voisins de x₁ est couverte.
- **Négatif** : la règle « distance ≤ 2 et k ≤ max(w) » échoue sur 6 classes fertiles. Avec k ≤ 30, elle échoue encore sur les mêmes 6.
- **Couche 2 bivariée (calculé ; démontré à partir de H2)** :
  - les points de couche 2 par le pivot P s'écrivent c = (kβ ± 1)P + βQ ;
  - faire varier k revient à appliquer P_P, et faire varier β revient à appliquer P_{x₁} ;
  - sur chaque coset (k mod lcm(s_P, m), β mod m²), d₂ est donc un polynôme de bidegré ≤ (3,3). L'argument est démontré à partir de H2 ;
  - contrôle : 6 cosets, grille 8×8, 6/6 conformes (`bivar.py`) ;
  - la couche 2 se ramène ainsi aux points entiers de courbes explicites de bidegré (3,3). Ce n'est **pas** un test fini automatique : il faudrait Siegel, ou Runge effectif.

## 4. Tâche 3 : jumelles et miroir

- **Calculé exactement, preuve complète via H1–H2** : pour les 10 rotations de (1,9,11,2,2) et de (1,2,2,11,9), **aucun zéro de d₂, donc aucun sol, à distance ≤ 1 de la bande** (`twins_layer01.txt`).
  - Il y a 27 droites par période, dont 16 ou 17 contiennent des points admissibles (6 classes mod 196 chacune). Tous les polynômes sont non nuls et sans racine entière.
  - Cela remplace l'échantillonnage |k| ≤ 10⁴ de G par un énoncé pour tout k.
- **Calculé exactement** : aucun zéro de d₂ à distance 2 via un sommet de couche 1 de paramètre k ≤ 200, pour le mot et le miroir (`twins_layer2_K200.txt`).
- **Pas de test fini.**
  - La seule règle bornée qui couvre les données à distance ≤ 2 (« couche ≤ 2, k ≤ max(w) ») est **fausse** sur 6 classes fertiles.
  - Les jumelles ressemblent justement à ces 6 classes, dont les sols connus sont à distance 3 à 5.
  - Une règle « distance ≤ 5 » serait compatible avec les données, mais elle n'est pas testable telle quelle : les paramètres se multiplient à chaque couche.

## Fichiers

- `farey.py` : bande, arêtes de bord, distance exacte.
- `lines.py` : droites de couche 1 (H1, H2).
- `census01.py` → `census01.txt`, `census01.pkl`.
- `d1params.py` → `d1params.txt`.
- `layer2.py` → `layer2_K30_*.txt`, `twins_layer2_K{30,200}.txt`.
- `soilsearch.py` → `soils_H*.txt`.
- Autres : `partnerdist.py`, `degcheck.py`, `bivar.py`, `test_dist.py`, `twins_layer01.txt`.

## Résumé (10 lignes)

1. (Démontré) La distance de Farey à la bande se calcule exactement : une seule arête de bord sépare x de la bande, puis on applique une récursion dans l'échelle.
2. (Démontré, H1–H2) Pour tout sommet p, admissible ou non, d₂ le long des voisins de p est ±(cubique en k) sur chaque classe mod s = (m/pgcd(m, pgcd(A f_p)))². Chaque droite de couche 1 se réduit donc à un calcul fini.
3. (Calculé, exact) Sur les 166 classes : distance minimale 0 pour 124 classes, 1 pour 20, 2 pour 16 ; ≥ 2 pour 6 classes dont les meilleurs sols connus sont à distance 3, 4 ou 5.
4. (Calculé) La réponse à « toujours ≤ 2 ? » est donc **non**. Pour ces 6 classes, aucun sol à distance 2 avec k ≤ 30. G comptait « 2 » pour « ≥ 2 ».
5. (Calculé) Couche 1 : paramètre k ≤ 5 < max(w) dans les 20 classes. Couche 2 : k ≤ 4 dans les 16 classes.
6. (Calculé) Le miroir compte : (1,1,1,9,7) est à distance 2, (1,1,1,7,9) n'a rien à distance 2 avec k ≤ 30.
7. (Calculé) Tous les zéros de d₂ rencontrés sont des sols : aucun contre-exemple à « d₂ = 0 ⇒ D_c ≡ 0 ».
8. (Calculé exactement, preuve complète) Jumelles et miroir, 10 rotations : aucun zéro de d₂ à distance ≤ 1, pour tout paramètre.
9. (Calculé exactement) Jumelles et miroir : aucun zéro de d₂ à distance 2 via un sommet de couche 1 de paramètre k ≤ 200. La couche 2 est un ensemble de courbes de bidegré (3,3) (calculé ; démontré à partir de H2).
10. (Négatif) Pas de test fini conditionnel : la règle bornée naturelle échoue sur 6 classes fertiles, et les jumelles leur ressemblent.
