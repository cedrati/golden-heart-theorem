# Piste QC2 : fin de QC (orbites de Q_cl) et le nombre 240

Agent QC2, 30/12/2026. Rien n'est commité. Scripts dans ce dossier ; ils importent `../QC/qclib.py`, `../MU/mulib.py`, `../MF/mflib.py`.
Étiquettes : **démontré (preuve écrite)**, **calculé** (exact, dans les bornes dites), **conjecture**, **interprétation**.

## 0. Réponse courte

- **A (négatif).** Les orbites mod 32 et 49 sont complètes et la séparation est réelle. Mais l'invariant mod 49 est simplement le coefficient du milieu de Q_cl mod 49, raffinement de la loi mod 7. L'invariant mod 32 est une étiquette invisible sur les valeurs de d₂ mod 32, qu'une classe fertile de m = 28, (1,27,27), partage avec les jumelles. Le test des sols de QC8 est le plus fort possible à chaque module, et un seul représentant par orbite suffit ; ppcm et 22 modules n'ajoutent rien à la loi mod 7. **Aucune obstruction locale.**
- **B.** Le 240 n'est pas forcé : le pgcd vaut 3, 15, 48, 96, 240 ou 480 selon la classe. Pour m = 28, il se lit sur Q_cl mod 240, puisque Y²H ≡ 70zY (mod 240). Le 5 des jumelles vient du contenu 10 de leur Q_cl. Aucun lien établi avec E₄ ou E₈. La valeur propre de Hecke est 1 + p³ pour toute classe et tout p ∤ m : 28 = 1 + 3³ = m est une coïncidence.

## A1. Les orbites sont-elles complètes ? Oui (`s1_orbits.py` → `s1_orbits.txt`)

**Calculé (exact, entiers mod M).** Pour M = 7, 16, 32, 64, 128, 256, 49, 343, 98, 196, 224, 1568 :
- trois jeux de générateurs indépendants (A : loi de tirage de QC, graine 101 ; B : autre loi, graine 202 ; C : autre loi **sans** T₁₄ ni L₁₄) donnent **exactement les mêmes orbites** pour les 6 classes ;
- test de clôture : 300 éléments d'une 4ᵉ loi (c jusqu'à 14·500), appliqués à tous les points de chaque orbite (ou à 2 000 points tirés), ne sortent jamais de l'orbite ;
- CRT : |orbite mod 1568| = |mod 32| × |mod 49| = 8 × 49 = 392 pour les 6 classes.
- La séparation est **réelle** : à tous ces modules (sauf 7 et 16), {jum, mir} forme une orbite sans aucune classe fertile. Tailles : 8 (mod 32), 16 (64), 64 (128), 256 (256), 49 (49, 98, 196), 16 807 (343).
- Contrôle : T₁₄, L₁₄, −I seuls ne suffisent pas mod 49 pour 3 classes (orbites de taille 7 au lieu de 49) ; les éléments aléatoires sont donc nécessaires, et ils suffisent.

## A2. Quel est l'invariant ? (`s2_invariant.py`, `s2b_invariant.py` → `.txt`)

**Mod 49 : c'est le coefficient du milieu B de Q_cl = (A, B, C), pris mod 49.**
- Calculé : les 6 Q_cl ont A ≡ C ≡ 0 (mod 7) ; et r_g a A ≡ C ≡ 0 (mod 7), B ≡ 0 (mod 49) (300/300 éléments aléatoires, en plus de 140 | r_g de QC1).
- Démontré à partir de ces deux faits calculés : pour g ∈ Γ₀⁰(14), b ≡ c ≡ 0 (mod 7) donc ad ≡ 1 (mod 49) et le milieu de Q|g vaut 2Aab + B(ad+bc) + 2Ccd ≡ B (mod 49). Donc B mod 49 est invariant, et chaque orbite est exactement {(7i, B, 7j)} : 49 éléments (calculé, conforme).
- Valeurs : jum, mir 25 ; cous 32 ; tem 16 ; c1483, c1538 37. Mod 7, B donne 4, 4, 2, 2 : **c'est la constante de la loi mod 7** (t = ±2 ou ±1). B mod 49 est son raffinement.
- Interprétation : c'est une étiquette fine (13 valeurs pour 40 classes de m = 28 dans QC4), pas un critère : (1,27,27), fertile, a B ≡ 2 comme tem ; plusieurs classes stériles ont aussi une valeur à elles seules (45, 24). Que les jumelles aient une valeur propre n'est donc pas significatif.

**Mod 32 : une étiquette à deux valeurs, invisible sur les valeurs de d₂ mod 32.**
- Calculé : l'orbite des jumelles est {(4i, 10 ou 18, 4i)}, celle des 4 fertiles {(4i, 26 ou 2, 4i)}, et **orbite fertile = orbite jumelle + 8(z+Y)²**.
- Démontré : 8(z+Y)² ≡ 0 (mod 32) pour z, Y impairs. Donc, dans des coordonnées convenables, **d₂ mod 32 est la même fonction sur X** pour les jumelles et les fertiles. L'invariant porte sur la forme Q_cl, pas sur les valeurs de d₂ mod 32.
- Les fonctionnelles linéaires de Q invariantes mod 16, 32, 64 prennent les mêmes valeurs pour les 6 classes (calculé) : l'invariant mod 32 n'est pas linéaire.
- Déjà dans QC4 (calculé par QC, non refait) : la classe fertile (1,27,27) a la même étiquette mod 32 que les jumelles, (0,10,0), ainsi que 19 classes stériles. **L'étiquette mod 32 ne sépare donc pas fertile et ouvert à m = 28** (négatif).
- Également calculé (`s2_invariant.txt` (b)) : sur X, Y²H est une forme quadratique mod 16, 32, 3, 5 et 240 (par ex. 70zY mod 240), mais pas mod 64, 7 ou 49.

## A3. Lien avec les zéros : aucun (`s3_soilobs.py` → `s3_soilobs.txt`)

**Le test de QC8 est le plus fort possible à chaque module.**
- Démontré (d'après QC7 et Z) : un sol en x ⟺ Q_cl ∈ L_x ∩ ℤ³ = Q_base + ℤ·pas. L'action affine préserve ℤ³ et envoie L_x sur L_{gx}. Donc : sol dans l'orbite t ⟺ l'orbite de Q_cl rencontre L_{x_t} ∩ ℤ³, **pour un seul x_t quelconque de l'orbite**.
- Réduire mod M donne la condition nécessaire « l'orbite de Q_cl mod M rencontre {Q_base + n·pas mod M} ». C'est exactement l'image mod M de la condition exacte : aucun test de congruence ne peut être plus fort à ce module.
- Calculé : avec **3 représentants x_t par orbite** (Y = 1, 9, 11), les réponses sont identiques. Un seul représentant suffit donc, comme prévu.
- Tester les sols suffit : un sol équivaut à une coïncidence (Z, `dna_iff`).

**Modules combinés.**
- Démontré : l'image de Γ₀⁰(14) mod M₁M₂ (M₁, M₂ premiers entre eux) est le produit des images, par CRT et parce que c'est un groupe de congruence. Le paramètre n mod M₁M₂ ↔ (n mod M₁, n mod M₂) se découpe de même. Le test au module ppcm est donc la conjonction des tests aux puissances de premiers.
- Calculé, pour confirmer : 98, 196, 224 et 1568 = 32·49 ne donnent rien de plus que la loi mod 7.

**Résultat (calculé), aux modules 2⁵…2⁸, 3, 9, 27, 81, 5, 25, 125, 7², 7³, 11, 13, 17, 19, 23 et leurs combinaisons ci-dessus :**
- seule la loi mod 7 sort : jum, mir et cous peuvent avoir un sol en t ∈ {2, 5} ; tem, c1483 et c1538 en t ∈ {1, 6} ;
- **aucun module n'interdit un sol aux jumelles dans t = ±2**, et cous a exactement les mêmes orbites permises ;
- aux modules 32 et 49, où l'orbite sépare, l'orbite jumelle **et** l'orbite fertile rencontrent toutes deux la droite des sols : **la séparation mod 32/49 est sans rapport avec les zéros** (négatif).

**Bilan A (négatif).** Aucun candidat ne vérifie « vrai pour les deux jumelles, faux pour chaque fertile ».
- Les étiquettes mod 32 et mod 49 séparent bien les jumelles des 4 fertiles, mais elles ne sont pas des obstructions.
- Il n'y a **pas d'obstruction locale** à un sol pour les jumelles aux modules testés.
- Interprétation : si les jumelles sont stériles, c'est un phénomène global, de type « échec du principe de Hasse », qu'aucune congruence sur Q_cl ne détectera. Ce n'est démontré que pour les modules testés.

## B1. D'où vient le 240 ? (`s4_gcd.py` → `s4_gcd.txt`)

**Il n'est pas forcé (calculé).** Sur les 1 309 classes (table `X/scan_all.tsv` de l'agent X, 200 points par classe, relue ici), le pgcd des d₂ vaut :

| pgcd | 0 | 3 | 15 | 48 | 96 | 240 | 480 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| classes | 2 | 361 | 210 | 386 | 25 | 305 | 20 |

Fertiles : 48, 96, 240 ou 480. Pour m = 28 : 3, 15, 48 et 240, 22 classes chacun.

**Structure (calculé, sur ces 1 307 classes de pgcd non nul) :**
- **v₃ = 1 toujours.** Le facteur 3 est universel ; il n'y a jamais de 9.
- v₅ ∈ {0, 1}, et **jamais de 5 quand 5 | m** (270 classes).
- v₂ ∈ {0, 4, 5} : m impair donne 2⁴ ; m pair de contenu 1 donne 2⁰ (pgcd 3 ou 15) ; m pair de contenu 2 donne 2⁴ ou 2⁵.
- Jamais de 7 dans le pgcd global : le 7 de 1680 ne vient que d'une orbite t.
- 480 = 2·240 apparaît (20 classes, dont 11 fertiles) : **240 n'est même pas le maximum**.

**Mécanisme pour les classes de m = 28, contenu 2 (calculé ; la déduction finale est une preuve écrite).**
- Calculé (1 658 points, et s2 (b) sur Y < 120) : la partie universelle K = Y²H(z/Y) vérifie K ≡ 70·zY (mod 240) sur X.
- Démontré à partir de ce fait : d₂ ≡ (70zY + Q_cl)(z, Y) (mod 240). La partie {2, 3, 5} du pgcd est donc lue sur **Q_cl mod 240**.
- Prédiction comparée au pgcd réel : **40 / 40** classes de QC4 en accord.
- Pour les jumelles, Q_cl ≡ (0, 170, 0) = −70zY (mod 240), d'où 240 | d₂. Pour cous, Q_cl ≡ (120, 170, 72) : le facteur 5 manque, d'où 48.
- Pour ce type de classes, 48 = 16·3 est toujours là (40 / 40). Le **5 est propre à la classe** : comme K ≡ 0 (mod 5), on a 5 | pgcd ⟺ 5 | contenu de Q_cl. Pour les jumelles, c'est le facteur 10 de −10·(30786, 123355, 165186) de B.
- **1680 = 7·240** sur l'orbite t = ±2 : le 7 vient de la loi mod 7 de B (preuve écrite de B), pas de E₄.

**Interprétation.**
- Le 240 des jumelles est le produit d'un 3 universel, d'un 2⁴ (selon la parité et le contenu) et d'un 5 de classe.
- Rien n'indique un lien avec la normalisation 240 = −8/B₄ de E₄ ni avec le réseau E₈. Que les seuls premiers « locaux » soient 2, 3 et 5 (les premiers p avec p − 1 | 4, ceux du dénominateur de B₄) est compatible avec un rôle des dénominateurs de Bernoulli. Mais ce n'est **pas démontré**, et 480 et l'absence de 5 quand 5 | m montrent que ce n'est pas tout.
- Ouvert : une preuve écrite de K ≡ 70zY (mod 240), et du facteur 3 universel.

## B2. 28 = 1 + 3³ : une coïncidence (`s5_hecke.py` → `s5_hecke_*.txt`)

**Démontré (c'est la preuve de MF3, qui n'utilise pas la valeur de m).**
- H¹(SL₂(ℤ), V₂) est de dimension 1, engendré par [P], de valeur propre σ₃(p) = 1 + p³ pour T_p.
- Pour p premier au niveau de Γ′ (dont les premiers sont ceux de m), T_p commute avec la restriction et avec la conjugaison par R.
- Donc **[C̃] a la valeur propre 1 + p³ pour toute classe et tout p ∤ m**, quel que soit m. Que m = 28 = σ₃(3) soit la valeur propre en p = 3 est fortuit : la même valeur 28 apparaît pour m = 5, 7, 11.

**Calculé (exact).** On résout T_pC̃ − λC̃ = cobord, avec un système complet de représentants de Γ′\Δ_p (le script de MF ne trouvait pas les représentants pour m ≠ 28) :

| classe | m | p testés | λ |
| --- | --- | --- | --- |
| (1,4,4) | 5 | 2, 3, 7, 11, 13 | 9, 28, 344, 1332, 2198 |
| (1,6,6) | 7 | 2, 3, 5, 11, 13 | idem |
| (2,2,9) | 7 | 2, 3, 5, 11, 13 | idem |
| (1,10,10) | 11 | 2, 3, 5, 7, 13 | idem |
| (1,9,11,2,2), jumelles | 28 | 3, 5, 11, 13 | 28, 126, 1332, 2198 |

C'est λ = 1 + p³ à chaque fois. Les p qui divisent m sont sautés, car l'opérateur n'y est pas standard.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `qc2lib.py` | action affine mod M en entiers, jeux de générateurs indépendants, orbites |
| `s1_orbits.py` / `.txt` | A1 : orbites mod 7…1568, 3 jeux de générateurs, test de clôture, CRT |
| `s2_invariant.py` / `.txt` | A2 : fonctionnelles invariantes, Y²H forme quadratique mod M ? |
| `s2b_invariant.py` / `.txt` | A2 : orbite fertile = jumelle + 8(z+Y)² mod 32 ; B mod 49 invariant |
| `s3_soilobs.py` / `.txt` | A3 : test des sols mod M (22 modules), 3 représentants par orbite |
| `s4_gcd.py` / `.txt` | B1 : pgcd sur 1 309 classes, mécanisme mod 240 pour m = 28 |
| `s5_hecke.py` / `s5_hecke_*.txt` | B2 : valeur propre de Hecke pour m = 5, 7, 11, 28 |
