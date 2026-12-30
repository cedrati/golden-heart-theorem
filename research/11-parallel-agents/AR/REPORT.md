# Piste AR : la route archimédienne (taille de d₂ le long des fractions continues)

Agent AR, 30/12/2026. Rien n'est commité. Scripts dans ce dossier ; `arlib.py` importe `../MU/mulib.py` et `../MF/mflib.py`.
Étiquettes : **démontré (preuve écrite)**, **calculé** (exact en `Fraction`, dans les bornes dites), **conjecture**, **interprétation**.
Coordonnées : celles de MF/t5 (V de t5, pas celle de B). Jumelles : V = (1, −101; 0, 1), Q = (−799680, −7578070, −22673280), f₁ = (−5, 17) ↦ (z, Y) = (−123, 17), x₁ = −123/17 = [−8; 1, 3, 4], d₂(f₁) = −1680.
Notations : A(h, k) = k²·s₃(h, k), φ(h, k) = −(h⁴ + k⁴ − 5h²k² + 3)/(120hk), P(z, Y) = 1120[A(z, 14Y) − A(14z, Y)] − 25610 z³/Y, de sorte que d₂ = P + Q_cl (MU4 ; P est le même pour les 6 classes).

## 1. d₂ comme somme sur les pas d'Euclide (`ar1_bhk.py`, `ar1_bhk.txt`)

**AR1 (démontré : réciprocité d'Apostol divisée par hk, citée, plus A(h+k, k) = A(h, k) et A(−h, k) = −A(h, k)).**

  A(h, k) = Σ_{i≥1} (−1)^{i−1} φ(r_i, r_{i−1}),  r₀ = k, r₁ = h mod k, r_{i+1} = r_{i−1} mod r_i,

et donc d₂ = 1120·[chaîne de z/(14Y)] − 1120·[chaîne de 14z/Y] − 25610 z³/Y + Q(z, Y) : deux algorithmes d'Euclide, chaque pas donnant un terme explicite.
- **Calculé** : A_bhk = k²s₃ sur 1 815 couples aléatoires ; d₂_bhk = MF.d2 sur 99 à 123 points admissibles de chacune des 6 classes (N < 60), 0 échec ; entier en 309 points aléatoires de hauteur 10⁹.
- **Calculé** (f₁) : d₂ = −1680 vient de cub + Q = 2 803 341 404 − 2 805 192 270 = −1 850 866, compensé par les termes de chaîne (le plus gros : 1120·φ(8, 115) ≈ 1,73·10⁶).

## 2. Deux symétries exactes hors de Γ′ (`ar2_sym.py`, `ar2_sym.txt`)

**AR2 (démontré, preuve écrite).** Pour z, Y > 0 premiers entre eux et à 14 : P(z, Y) = P(Y, z), et P est impair en z.
- *Preuve.* Réciprocité appliquée à (z, 14Y) et à (14z, Y) : A(z,14Y) = φ(z,14Y) − A(14Y,z), A(14z,Y) = φ(14z,Y) − A(Y,14z). Or 1120[φ(z,14Y) − φ(14z,Y)] = 25610(z³/Y − Y³/z) : les termes hk/24 et 1/(40hk) s'annulent, et 1120(2744/120 − 1/1680) = 25610. Donc P(z,Y) = −1120[A(14Y,z) − A(Y,14z)] − 25610Y³/z = P(Y,z). ∎
- Remarque : c'est ce calcul qui explique le coefficient −25610 du cubique : il est **exactement** le terme de tête de la réciprocité.

**Conséquences (démontré), pour toute classe de m = 28, Q = (a, b, c) :**
- (i) échange σ : d₂(z, Y) − d₂(Y, z) = (a − c)(z² − Y²) ;
- (ii) S : d₂(z, Y) + d₂(−Y, z) = (a + c)(z² + Y²) ;
- (iii) forme « non réduite » : pour z > 0, d₂ = Q(z, Y) − 25610Y³/z − 1120[A(14Y, z) − A(Y, 14z)].
- **Calculé** : 0 échec sur 400 tirages par classe (hauteurs jusqu'à 10⁹), et accord avec MF.d2 aux points images.
- σ conserve zY, donc **σ envoie l'orbite de f₁ sur elle-même** (les orbites sont étiquetées par zY mod 7, MF) et normalise Γ₀⁰(14). Pour les jumelles, a − c = 21 873 600 = 1680·13 020. Donc un zéro p de l'orbite équivaut à d₂(σp) = −21 873 600(z² − Y²) (démontré). Ce n'est **pas** une obstruction : (i) vaut pour les classes fertiles aussi.

## 3. Où sont les petites valeurs : près de l'axe de E (`ar3_box.py`, `ar12_nearmiss.py`)

**Calculé (complet dans la boîte).** Tous les points admissibles de l'orbite (zY ≡ ±2 mod 7) avec 1 ≤ Y ≤ 3000 et |z| ≤ 30Y : 13 682 854 points.
- |d₂| ≤ 5040 : **13 points, tous avec |d₂| = 1680. Les valeurs 3360 et 5040 n'apparaissent jamais** (`ar3_twins_3000.txt`).
- Niveaux suivants dans la boîte : |d₂|/1680 ∈ {1, 14, 15, 22, 24, 25, 26, …} (`ar3_twins_3000_levels.txt`). Dans le fichier de S2 (n ≤ 10¹¹, n ≡ 0, ±1 mod 5) : {1, 9, 14, 15, 22, …}, avec 82 points à 1680. Donc 2·1680 à 8·1680 manquent aussi là (calculé).
- Les 13 points ont x ∈ [−7,2432 ; −7,1333]. Ce sont exactement les voisinages des deux points fixes de E (en coordonnées x) :
  ξ₁ = −7,24311 = [−8; 1, 3, 8, 1, 4, (2, 2, 2, 1, 7, 1, 4)…], ξ₂ = −7,13500 = [−8; 1, 6, 2, 2, 4, (1, 7, 1, 2, 2, 2, 4)…], racines de n(x, 1) = 3626x² + 52135x + 187390 (discriminant 153 665).
- Leurs fractions continues commencent par [−8; 1, 3] (côté ξ₁) ou [−8; 1, 6] (côté ξ₂), puis un préfixe de ξ, puis une queue courte : par exemple −123/17 = [−8; 1, 3, 4], −1311/181 = [−8; 1, 3, 8, 1, 4], −6871/963 = [−8; 1, 6, 2, 2, 4, 1, 4]. La liste complète est dans `ar12_nearmiss.txt`.
- **Contrôle** : les 13 points sont dans la liste de S2, avec le même |d₂|. Ils correspondent à 10 valeurs de n (E-orbites) ; f₁ a n = 821.
- **Même image dans les classes fertiles** (calculé, boîte Y ≤ 1500, |x| ≤ 30) : tous les zéros du témoin (13) et de la cousine (18) sont près des points fixes de leur E (témoin : [−9,7255 ; −9,6016] ; cousine : [5,3995 ; 5,7995]).
- **Interprétation.** Ce n'est pas une surprise : d₂ est E-invariant, et un point de hauteur Y loin de l'axe a n ≍ Y². La « bande de Farey » de l'agent G est la bonne fenêtre. La route archimédienne se joue donc près de l'axe, pas près des racines du cubique p(x) = −25610x³ + Q(x, 1) : celui-ci dépend du choix de V.

## 4. Familles à un paramètre : d₂ est un polynôme explicite (`ar5lib.py`, `ar4_fam.py`, `ar7_lead.py`)

Famille F(w, τ) : x(t) = [w; t, τ], où w est un préfixe fixé, t le quotient partiel libre et τ une queue fixée. On a (z, Y) = t·u + v (droite du réseau), et le pas t ↦ t + 14 est la parabolique fixant la pointe c₀ = [w] = P/Q.

**AR5 (démontré, preuve écrite).** Sur chaque classe t ≡ t₀ (mod 14), d₂ est un polynôme de degré ≤ 3 en t.
- *Preuve.* La parabolique π = I + 14·c₀·c₀^⊥ (c₀^⊥ = (−Q, P)) a ses coefficients hors diagonale multiples de 14, donc π ∈ Γ₀⁰(14) (= Γ′ en coordonnées (z, Y), MU3). Le cocycle de MF est, pour π fixé, une forme quadratique C̃_π(v) (démontré, MF). On a d₂(πᵏv) = d₂(v) + Σ_{j<k} C̃_π(v + 14j·det(c₀, v)·c₀). Chaque terme est un polynôme de degré 2 en j, donc la somme est de degré 3 en k. ∎
- Les racines entières se testent donc **exactement et sans borne sur t** (une famille contient une infinité de points, de hauteur non bornée).
- **Contrôle** (calculé) : chaque polynôme, interpolé sur 4 points, est vérifié exactement sur 3 points supplémentaires (assert, 0 échec).

**Coefficient dominant (calculé, 400 familles aléatoires × 3 classes, `ar7_lead.txt`).** Soit p le numérateur de [τ] (p = 1 si τ est vide).
- c₀ admissible : degré 2, et coef(t²) = d₂(c₀)·p². C'est la loi parabolique de V, lue en fraction continue.
- c₀ non admissible : degré 3, coef(t³) = ±κ·p², avec κ = 10 (2 | PQ, 7 ∤ PQ), 6400 (7 | PQ, PQ impair), 1590 (2 et 7 séparés) ou 25610 (14 | P ou 14 | Q).
- Ce sont les « résidus » des pointes non admissibles. Par exemple, à 2 | Q : −1120·16/1680 + 1120·196·14/(120·14⁴) = −10, d'où κ = 10 (calcul de résidu vérifié à la main, cohérent avec MU1).
- La même table vaut pour les trois classes (calculé).
- **Une famille sur une pointe admissible ne contient aucun point admissible** (démontré : parité, det = ±1). Les seules familles utiles sont donc sur des pointes non admissibles.

**Régime où le terme principal domine (démontré, élémentaire).** Pour t > 1 + max_i |c_i/c_dom| (borne de Cauchy), |d₂| > 0.
- **Négatif** : cette borne est inutile en pratique. Pour une pointe non admissible κ = 10, alors que coef(t²) vaut 10⁷ à 10¹² (`ar7b_probe.txt` : −3,4·10⁹ pour [10; 4, t]). La racine réelle t* ≈ −coef(t²)/(κp²) est énorme : c'est le point où le « pic » de la pointe c₀ compense la partie régulière.
- **Formes qui permettent la compensation (calculé).** (a) t petit (t ≤ 24 dans tous les cas vus), où les quatre coefficients se compensent ; c'est le cas de **tous** les quasi-zéros et de tous les zéros primitifs fertiles trouvés. (b) t proche de la grande racine t*, où |d₂(t*±1)| ≈ κp²t*² est énorme : un zéro y exige une racine entière exacte.

## 5. Balayage des familles près de l'axe (`ar6_scan.py`)

On prend w = [a₀, a₁, …, a_{L−1}] avec 1 ≤ aᵢ ≤ B, et [w] à moins de 0,3 de l'axe ; τ de longueur ≤ 1 (quotients ≤ B) ou 2 (quotients ≤ 4). On garde toutes les classes t₀ mod 14 admissibles (et, pour les jumelles, dans l'orbite de f₁), et toutes les racines entières t ≥ 1.

| Classe | B, Lmax | Familles | Polynômes | Identiquement nuls | Racines entières (points) |
| --- | --- | --- | --- | --- | --- |
| Jumelles (orbite f₁) | 12, 5 | 91 524 | 106 590 | 0 | **0** |
| Témoin (1,1,1,2,1,2,1,2,6) | 6, 4 | 5 244 | 18 284 | 0 | 4 : −107/11, −125/13, −965/99, −1181/123 |
| Cousine (2,2,5,5,5) | 6, 4 | 5 934 | 20 972 | 4 ([5,2,2; t,3,3], …) | 4 : 27/5, 29/5, 1597/275, 1541/285 |

- **Calculé : aucun zéro des jumelles sur 106 590 familles infinies**, toutes hauteurs confondues. Cela va au-delà de la borne n ≤ 10¹¹ de S2 (t non borné), mais ne couvre que ces formes de fraction continue.
- Sur ces familles, les seules petites valeurs sont |d₂| = 1680 (6 points, tous déjà dans la boîte du §3). Jamais 3360 ni 5040.
- **Les zéros fertiles apparaissent bien** (point 3 de la tâche) :
  - témoin : [−10, 3, 1; t] a d₂(t) = 10(t − 24)(t² − 15t − 22) ;
  - cousine : [5, 2; t] a d₂(t) = −2(t − 7)(t − 2)(5t − 204) ;
  - les familles identiquement nulles de la cousine sont celles d'une pointe-zéro c₀ = 27/5 (la symétrie parabolique de Z/O) ;
  - les zéros primitifs (sans position « NUL ») sont 5 pour le témoin et 2 pour la cousine dans la boîte (`ar5_fertile.txt`). Tous les autres zéros de la boîte sont dans une famille identiquement nulle.

## 6. Jumelles contre fertiles : les polynômes (`ar8_compare.py`, `ar10_disc.py`, `ar11_rat.py`, `ar11b_rat_allorb.py`)

- **Quasi-zéros des jumelles (calculé).**
  - [−8; 1, 3, t] : d₂ = 10(t³ − 75t² + 578t − 1344), avec racines 66,63 et 4,19 ± 1,63i ; à t = 4, d₂ = −1680.
  - [−8; 1, 6, t] : d₂ = 30(53t³ − 217t² + 138t + 224), avec racines −0,71 et 2,40 ± 0,48i.
  - **Le même polynôme t³ + 51t² − 430t + 1008 revient pour trois préfixes différents.**
  - Image : un quasi-zéro est un entier proche d'une **paire de racines complexes** ; un zéro fertile est une racine rationnelle.
- **Obstruction candidate 1, « pas de cubique à 3 racines réelles » : fausse** (calculé). 114 des 287 cubiques des jumelles (B = 6, L = 4) ont 3 racines réelles. Leur plus petite distance à un entier du bon résidu est 1,7·10⁻³ pas de 14.
- **Obstruction candidate 2, « irréductible sur ℚ » : plausible mais non démontrée.** Nombre de polynômes ayant une racine rationnelle :

  | Classe | Racine rationnelle | Racine entière |
  | --- | --- | --- |
  | Jumelles (orbite de f₁) | 0 sur 497 | — |
  | Jumelles (toutes orbites) | 2 sur 1 490 (7/2 et −5/4) | 0 |
  | Miroir | 9 sur 6 196 | 1, hors résidu |
  | Témoin | 56 sur 5 586 | 40 |
  | Cousine | 120 sur 6 072 | 114 |

  **Interprétation** : dans les classes fertiles, les racines rationnelles viennent surtout des zéros eux-mêmes, car un zéro donne une racine dans chaque famille qui le contient. Le contraste est donc en grande partie **tautologique**. Ce n'est pas une obstruction indépendante.
- **Négatif : pas de réduction à un nombre fini de polynômes** (calculé, `ar9_twins.txt`). Nombre de polynômes distincts (en s = (t − t₀)/14, au signe près) :

  | B, Lmax | 4, 3 | 6, 3 | 6, 4 | 8, 4 | 10, 4 |
  | --- | --- | --- | --- | --- | --- |
  | Polynômes | 25 | 75 | 497 | 1 210 | 2 348 |
  | Distincts | 21 | 64 | 422 | 1 085 | 2 143 |

  Environ 90 % sont distincts, sans saturation. Les répétitions (comme t³ + 51t² − 430t + 1008) viennent de symétries (σ du §2, E) ; elles ne suffisent pas.

## 7. Bilan

**Démontré :**
- AR1, l'écriture de d₂ sur les deux chaînes d'Euclide ;
- AR2, P(z, Y) = P(Y, z), avec ses deux identités σ et S, valables pour toute classe de m = 28 ;
- AR5, d₂ cubique en t sur chaque famille à un paramètre (via le cocycle de MF) ;
- une famille sur une pointe admissible ne contient aucun point admissible.

**Calculé :**
- les quasi-zéros sont tous à |d₂| = 1680, jamais 3360 ni 5040 (boîte Y ≤ 3000, et S2) ;
- ils sont tous près de l'axe de E ;
- la table des coefficients dominants (κ = 10, 6400, 1590, 25610 ; d₂(c₀)p² pour c₀ admissible) ;
- 106 590 familles infinies des jumelles sans zéro ; le même balayage retrouve les zéros du témoin et de la cousine.

**Négatif :**
- le terme principal (le pic de la pointe) ne domine que pour t ≳ 10⁷–10¹², et les compensations ont lieu à t petit ;
- pas de règle de discriminant ;
- pas de finitude des polynômes de famille ;
- aucune obstruction qui distingue les jumelles et résiste au test des classes fertiles.

**Conjecture (inchangée)** : d₂ ≠ 0 sur l'orbite de f₁, et même |d₂| ≥ 1680.

**Ouvert, le plus prometteur ici :**
- expliquer pourquoi les valeurs 2·1680 à 8·1680 n'apparaissent pas : un « trou » au-dessus de 1680 est plus fort que d₂ ≠ 0, mais il est peut-être plus structurel ;
- comprendre les répétitions de polynômes (familles reliées par σ, E et les pompes de LV/PU).

## 8. Fichiers

| Fichier | Rôle |
| --- | --- |
| `arlib.py` | BHK exact et flottant, classes (V, Q), conversions f ↔ (z, Y) |
| `arvec.py` | BHK vectorisé (numpy) |
| `ar1_bhk.py` / `.txt` | vérification de AR1 |
| `ar2_sym.py` / `.txt` | symétries σ, S, forme non réduite |
| `ar3_box.py`, `ar3_*.txt`, `ar3_*.json` | boîtes complètes (jumelles Y ≤ 3000 ; témoin et cousine Y ≤ 1500) |
| `ar4_fam.py` | premier essai de familles (sympy) |
| `ar5lib.py`, `ar5_fertile.py` / `.txt` | familles exactes ; zéros fertiles par position libre |
| `ar6_scan.py`, `ar6_*.txt` | balayage des familles près de l'axe |
| `ar7_lead.py` / `.txt`, `ar7b_probe.py` / `.txt` | coefficients dominants |
| `ar8_compare.py` / `.txt` | polynômes des zéros fertiles et des quasi-zéros |
| `ar9_distinct.py`, `ar9_twins.txt` | nombre de polynômes distincts |
| `ar10_disc.py` / `.txt` | test du discriminant |
| `ar11_rat.py`, `ar11b_rat_allorb.py` / `.txt` | racines rationnelles |
| `ar12_nearmiss.py` / `.txt` | quasi-zéros : n, fraction continue, préfixe de ξ, contrôle S2 |
