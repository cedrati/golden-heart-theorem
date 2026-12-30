# Piste GAP : le « trou » 2..8 au-dessus du niveau 1680 (jumelles, orbite de f₁)

Agent GAP, 30/12/2026. Rien n'est commité ; seuls des fichiers neufs dans ce dossier. `gaplib.py` importe `../AR/arlib.py` (et donc MU, MF).
Étiquettes : **démontré (preuve écrite)**, **calculé** (exact, dans les bornes dites), **conjecture**, **interprétation**.
Notations : n(z, Y) = det(E f, f)/28 (forme E-invariante au signe près, disc 153 665) ; s = d₂·signe(n), k = s/u où u = pgcd de l'orbite (1680 pour l'orbite t = zY mod 7 = ±2 des jumelles). Chaque E-orbite est comptée une fois.

*(Rapport écrit progressivement ; complet.)*

## 0. Outil : énumération complète par E-orbites (`gap2_enum.py`, `gap2_check*.py`)

- **Démontré (vérifié numériquement)** : d₂(Ef) = −d₂(f) et n(Ef) = −n(f) (det E = −1) ; donc s = d₂·signe(n) est E-invariant. *Preuve de la 2ᵉ : det(E·Ef, Ef) = det E·det(Ef, f).* La première est un calcul (0 échec sur 3 classes × ~180 points) ; elle découle de MF (d₂ est la primitive du cocycle), mais je ne la redémontre pas.
- Un représentant par orbite {±Eʲf} : domaine 1/λ ≤ |L₁/L₂| < λ (Lᵢ = z − ξᵢY, λ ≈ 784, E multiplie |L₁/L₂| par λ²), Y > 0. Filtre flottant (BHK vectorisé, erreur mesurée ≤ 1,1·10⁻⁸Y², marge 2·10⁴ + 5·10⁻⁸Y²), confirmation exacte en `Fraction`.
- **Calculé** : pour |n| ≤ 10⁹, 5 167 686 orbites admissibles pour les jumelles. Les couples (n, s) avec |d₂| < 480 000 coïncident **exactement** (multiensembles, signe compris) avec ceux de S2 pour les jumelles, le miroir, le témoin et (1,4,8,3,5) (`gap2_check2.txt`).
- **Calculé, remarque** : pour les jumelles, le témoin et (1,4,8,3,5), n ≡ 0, ±1 (mod 5) **toujours** (c'est automatique : le filtre mod 5 de S2 est vide pour ces classes, donc les données S2 des jumelles jusqu'à 10¹¹ sont **complètes**). Pour la cousine (2,2,5,5,5), n ≡ 0, ±2 (mod 5) : S2 n'en gardait que n ≡ 0, d'où 6 467 couples chez S2 contre 55 068 ici. Les zéros de la cousine ont tous n ≡ 0 (mod 5).

## 1. L'ensemble des niveaux, multiplicités, première apparition (`gap1_levels.py`, `gap3_firstocc.py`)

Jumelles, orbite t = ±2, n ≤ 10¹¹ (complet), k = s/1680 : [+a/−b, n₀] = nombre d'orbites de niveau +k et −k, et le plus petit n.

| k | 1 | 9 | 14 | 15 | 22 | 24 | 25 | 26 | 35 | 36 | 56 | 60 | 65 | 74 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| +/− | 44/38 | 2/5 | 39/43 | 11/7 | 20/10 | 59/57 | 46/50 | 40/42 | 17/17 | 53/64 | 31/34 | 0/1 | 28/29 | 3/0 |
| n₀ | 149 | 2,7·10⁷ | 289 | 4,4·10⁶ | 3,0·10⁵ | 1031 | 2371 | 4289 | 95 611 | 5815 | 7481 | 2,3·10¹⁰ | 13 165 | 1,2·10¹⁰ |

- **Calculé** : 55 niveaux |k| ≤ 300 (densité 0,18). Ni 0 ni 2..8.
- **Calculé : l'ensemble n'est pas stabilisé.** Nombre de niveaux |k| ≤ 300 déjà vus à n ≤ 10ʲ : 2 (10³), 10, 26, 31, 36, 39, 44, 50, **55 (10¹¹)**. De nouveaux niveaux apparaissent à chaque décade, souvent « rares » (1 à 5 orbites, n₀ grand : 60, 74, 99, 105, 125…). Pour |k| ≤ 40 : 2, 6, 7, 8, 9, 10 (10⁸), puis 10, 10, 10 : rien de neuf sur 3 décades.
- Deux types de niveaux (**interprétation**) : « abondants » (n₀ petit, multiplicité qui croît comme log n, cf. pompage de LV) et « sporadiques » (n₀ grand, multiplicité 1–5).

## 2. Congruences (`gap4_cong.py`, `gap4_cong.txt`)

- **Calculé** (orbite **entière**, |n| ≤ 10⁷, 17 254 points, d₂ exact) : tous d₂ ≡ 0 (mod 1680) ; s mod M prend **tous** les résidus, 0 compris, pour M = 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 32, 49.
- **Calculé** : les niveaux observés (S2, 104 niveaux signés) couvrent aussi tous les résidus mod 2, …, 27 (0 compris). **Aucune congruence sur s n'exclut 0 ni 2..8.**
- **Calculé (loi exacte sur ces points)** : s mod 4 est une fonction de n mod 16 : n ≡ 1, 3, 5, 7, 9, 11, 13, 15 ↦ s ≡ 2, 1, 1, 0, 0, 3, 3, 2. Donc s = 0 exige n ≡ 7, 9 (mod 16), compatible avec la classe. C'est la loi « mod 16 » de LV, en unités 1680. Le témoin (t = ±1) a une loi analogue (s = 0 exige n ≡ 5, 11 mod 16) et ses zéros la respectent.
- **Réconciliation avec QC2** : QC2 dit qu'aucune congruence sur d₂ n'exclut 0 ; c'est cohérent. Le trou n'est **pas** une condition de résidu : 2..8 sont permis par toutes les congruences testées.

## 3. Formes binaires (`gap5_forms.py`, `gap5_forms.txt`)

- **Calculé (négatif)** : aucun discriminant non carré |Δ| ≤ 200 000 ne représente (même non primitivement, critère local exact) les 55 niveaux > 0 observés. Pour Δ = 153 665, 614 660, 153 665·{9, 16, 25, 196}, 784² ± 4 : des niveaux observés (15, 22, 24, …) ne sont pas représentés, et la plupart de 2..8 le sont.
- **Interprétation** : l'ensemble des niveaux n'est pas l'ensemble des valeurs d'une forme binaire, même au sens local. Il n'est pas non plus figé (§1), ce qui exclut une description par une forme fixe sur un réseau fixe.

## 4. Contrôle : classes fertiles et autres orbites (`gap1_levels.txt`, `gap3_firstocc.txt`, `gap6_control.txt`, `gap7_dist.txt`)

**Les trous existent aussi dans les classes fertiles, avec 0 présent (calculé, n ≤ 10⁹, énumération complète).** Niveaux |k| ≤ 40 sur les orbites de pgcd 1680 :

| Classe, orbite | Niveaux ≤ 40 | Trous notables |
| --- | --- | --- |
| jumelles t = ±2 | 1, 9, 14, 15, 22, 24, 25, 26, 35, 36 | 0 ; 2–8 ; 10–13 ; 16–21 ; **27–34 (le plus long)** |
| témoin t = ±1 | 0, 1, 2, 6–11, 16, 19, 20, 21, 23, 24, 29, 30, 34, 39, 40 | 3–5 ; 12–15 ; 25–28 |
| (1,4,8,3,5) t = ±1 (= c1538) | 0, 3, 4, 6–11, 14, 15, 16, 18, 19, 20, 22, 23, 30, 34, 40 | 1–2 ; 5 ; 24–29 |
| cousine t = ±2 (unité 336) | 0, 7, 17, 20, 33, 37, … | **1–6** juste au-dessus de 0 |
| (1,27,27) (S2, unité 1680) | 0, puis rien jusqu'à 231 | 1–230 |

- **Calculé** : la cousine a un trou 1–6 (en unités 336) juste au-dessus de 0, et (1,27,27) un trou 1–230 au-dessus de 0. **Un trou au-dessus du plus petit niveau ne dit donc rien sur la présence de 0.**
- **Calculé** : chez les jumelles, 2–8 n'est même pas le plus long trou dans [0, 40] : 27–34 est plus long.
- **Autres orbites des jumelles (unité 240)** : niveaux ±20, ±34, ±48, ±57, … ; |d₂| ≥ 4800 partout, alors que 240, 1440, 1920, 3120, 3600 sont permis par la loi mod 7 (calculé). Sur ces orbites, d₂ ≢ 0 (mod 7·240) par la loi mod 7 (LV/QC, B) : le zéro y est exclu pour une raison locale, et le trou y est pourtant comparable.
- **Différence réelle (calculé, `gap7_dist.txt`, toute l'orbite, n ≤ 10⁷)** : la loi de r = s/(2n) est beaucoup plus pauvre près de 0 chez les jumelles. P(|r| < 0,02) = 0,0027 contre 0,025 (témoin) et 0,024 (1,4,8,3,5) : un facteur ≈ 9. La médiane de |r| vaut 10,2 contre 4,0 et 5,3. C'est vrai sur les **trois** orbites des jumelles (0,0019 ; 0,0027 ; 0,0026).
- Conséquence (**calculé**) : à n ≤ 10⁹, 202 orbites ont |s| ≤ 40·1680 chez les jumelles, contre 4 459 (témoin) et 3 763 (1,4,8,3,5).
- **Interprétation.** L'ensemble des niveaux des jumelles est un ensemble épars, environ 20 fois moins alimenté près de 0 que celui des classes fertiles. Les trous (2–8, 10–13, 16–21, 27–34…) sont ce qu'on attend d'un ensemble aussi pauvre. Le trou 2–8 n'a rien de spécial.

## 5. Quasi-zéros : un groupe de symétries exactes de d₂ (`gap8`–`gap11`, `gap14_proofs.txt`)

**5.1 Forme des fractions continues (calculé, `gap8_nearmiss_1e9.txt`, 40 orbites de niveau 1 à n ≤ 10⁹).** Le représentant de plus petit Y s'écrit toujours [−8; 1, 3, …] ou [−8; 1, 6, …], puis une concaténation de blocs courts tirés d'un petit répertoire (1,2,2 ; 1,4 ; 1,3 ; 1,7,1,4 ; 1,1,2,1,2,2 ; 1,3,1,2,2 ; 3,3,1,4 ; …). Les blocs se répètent : [−8; 1, 6, 2, (1,1,2,1,2,2)ʲ] pour j = 0, 1, 2 ; [−8; 1, 6, 2, 1, 3, (1,2,2,1,3)ʲ, 1, 2, 2] ; [−8; 1, 3, 3, 5, (1,4)ʲ]. Ce ne sont pas des convergents de ξ₁, ξ₂ (sauf −107/15 = [−8; 1, 6, 2] et −1311/181, qui sont des convergents). Le préfixe commun avec ξ est court (3 ou 4 termes), et la périodicité de ξ (période 2,2,2,1,7,1,4, de longueur impaire, d'où det E = −1) n'y joue pas de rôle direct.

**5.2 Théorème GAP1 (démontré : preuve écrite + vérification finie exacte).** Soit K = {γ ∈ Γ₀⁰(14), det γ = 1 (coordonnées (z, Y)) : d₂(γv) = d₂(v) pour tout v admissible}.
- (i) K est un sous-groupe, et {γ ∈ Γ′ : C̃_γ = 0} = K.
- (ii) Les 26 matrices de `gap10_twins_K.json` sont dans K. Par exemple (−21565, −156198; 2982, 21599), de trace 34, et (−227361, −1644664; 31864, 230495), de trace 3134.
- *Preuve.* MF2 (démontré pour les jumelles) : d₂(γv) − d₂(v) = C̃_γ(v), où C̃_γ est une forme quadratique binaire. (i) découle de la relation de cocycle C̃_{γδ} = C̃_γ|δ + C̃_δ. (ii) Pour chaque γ, on calcule exactement C̃_γ en 8 points admissibles deux à deux non proportionnels, et on trouve 0 partout. Or une forme binaire de degré 2 non nulle a au plus 2 zéros projectifs, donc C̃_γ = 0. ∎
- Γ₀⁰(14) préserve l'admissibilité et t = zY mod 7, car ad ≡ 1 (mod 7). On a calculé 70 candidats (blocs de fractions continues des quasi-zéros) : 26 ont C̃ = 0 et 44 ne l'ont pas. Le témoin donne 92 éléments sur 500 candidats, et (1,4,8,3,5) en donne 19 sur 162 (calculé ; pour ces classes MF2 n'est que calculé).
- **Interprétation.** Ce sont, en coordonnées (z, Y), les pompes de LV/PU/MK. On retrouve la trace 34, et pour l'élément de trace 34 le plus court, tr(Eγ) = −44 et tr[E, γ] = 557 426 : exactement le (34, −44) et le κ des jumelles chez MK. Mais l'énoncé est **global** : un tel γ conserve d₂ en **tout** point, pas seulement le long d'une famille. Corollaire (démontré) : si γ ∈ Γ′ et d₂(v) = d₂(γv) = d₂(γ²v) = d₂(γ³v), alors C̃_γ a 3 zéros, donc C̃_γ = 0, et d₂ est conservé par γ **en tout point**. Ce n'est pas seulement le long de la famille. C'est l'analogue, dans ce cadre, du critère à 4 valeurs de PU ; l'identification exacte avec les pompes matricielles de PU n'est pas faite.

**5.3 Une suite explicite de quasi-zéros (démontré).** Soit P = (−8, 1, 6, 2), w = (1, 1, 2, 1, 2, 2), g = M_P M_w M_P⁻¹ = (−4060, −29369; 569, 4116) et v_j = gʲ(−107, 15), c'est-à-dire x_j = [−8; 1, 6, 2, wʲ].
- Alors g ∉ Γ′, mais g² ∈ K (élément (ii) ci-dessus), d₂(v₀) = 1680 et d₂(v₁) = −1680 (exact).
- Donc **d₂(v_{2i}) = 1680 et d₂(v_{2i+1}) = −1680 pour tout i ≥ 0**. Les v_j sont admissibles, sur l'orbite t = ±2, et deux à deux distincts (g est hyperbolique, de trace 56). Vérifié aussi directement pour j ≤ 6, jusqu'à n ≈ 3·10²² (`gap9_family.py`).
- **Calculé** : d₂(gu) = −d₂(u) pour 300 points aléatoires u. g serait une anti-symétrie, comme E, mais ce n'est pas démontré (g ∉ Γ′).
- De même, [−8; 1, 3, 3, 5, (1,4)ʲ] alterne 23 520 / −1680 pour j ≤ 6 (son g a une trace 6, et g² une trace 34, dans K).

**5.4 Tous les quasi-zéros connus forment 2 orbites (calculé, `gap11_cores_twins_1e10.txt`).** On fait une descente gloutonne sur n par K₀ = ⟨E, les 26 éléments⟩.
- **Les 51 orbites de niveau |k| = 1 avec n ≤ 10¹⁰ se ramènent à 2 cœurs : n = 149 (x = −107/15) et n = 67 787 141 (x = −129769/18189).**
- Ce n'est qu'en partie tautologique, car K₀ est extrait des fractions continues de ces mêmes points. Les autres niveaux se réduisent aussi, sans avoir servi à construire K₀ : |k| = 9, 14, 15, 22, 24, 25, 26, 35, 36 donnent 2, 4, 3, 4, 4, 4, 4, 4, 8 cœurs.
- **Contrôle** (calculé) : le témoin donne 236 zéros → 11 cœurs, et 41 orbites de niveau 1 → 4 cœurs. Avec le K₀ de (1,4,8,3,5), extrait d'un plus petit nombre de points, la réduction est faible (87 zéros → 62). La réduction dépend des générateurs trouvés, pas de la fertilité.
- **Interprétation.** Chaque niveau est une réunion de K-orbites, et les petits niveaux n'ont que quelques cœurs. « 0 ∉ L » équivaut à « aucune K-orbite admissible de t = ±2 n'a d₂ = 0 ». C'est la reformulation de MF (C̃_γ(f₁) ≠ −d₂(f₁)) à quotient près par K. **Ce qui gouverne les niveaux suivants, ce sont les cœurs.** Ils apparaissent à n arbitrairement grand (niveau 9 : premier cœur à n = 2,7·10⁷ ; niveau 14 : nouveaux cœurs à 1,5·10⁹ et 7,7·10⁹), si bien qu'aucun énoncé fini n'en sort.
- **Négatif** : K₀ ne relie pas les deux cœurs du niveau 1. Je n'ai ni la structure de K (indice infini dans Γ′ : sinon d₂ ne prendrait qu'un nombre fini de valeurs, démontré par cet argument), ni une liste complète de générateurs.

## 6. Bornes inférieures écrites (`gap13_fam.py`, `gap14_proofs.txt`)

**Démontré (preuve écrite + vérification finie).** Sur les familles [−8; 1, 3, t] et [−8; 1, 6, t] (orbite t = ±2 ; d₂ est cubique en t par AR5, et le polynôme est exact par interpolation sur 4 points, vérifiée sur 3 autres) :
- [−8; 1, 3, t], t ≡ 4 (mod 14) : d₂ = 10t³ − 750t² + 5780t − 13440 ;
- [−8; 1, 3, t], t ≡ 8 : même polynôme avec 20160 pour terme constant ;
- [−8; 1, 6, t], t ≡ 2, 12 : d₂ = 1590t³ − 6510t² + 4140t + 6720.

Pour t ≥ T, |d₂| ≥ t²(|c₃|t − |c₂| − |c₁| − |c₀|) > 1680 ; pour t < T, la vérification est exacte. Donc **|d₂| ≥ 1680 sur ces 4 familles infinies, et les seules valeurs < 9·1680 sont −1680 (t = 4) et 1680 (t = 2)**. Le trou 2..8 y est donc démontré, mais seulement sur ces familles.

**Calculé** : sur les 1 380 familles AR (B = 6, L ≤ 4) des jumelles, toutes les valeurs |d₂| ≤ 40·1680, pour tout t (sans borne), sont {1, 14, 15, 22, 24, 25, 26, 35, 36}·1680 : jamais 2..8. **Contrôle** : sur les familles du témoin, on trouve {0, 1, 6, 7, 9, 10, 16, 19, …}·1680. Le témoin a donc lui aussi un trou (2..5) sur ses familles, avec 0 présent. Grand balayage (B = 12, L ≤ 5) : voir §7.

**Négatif** : je n'ai pas de borne |d₂| ≥ 1680 « près de l'axe » en général. Le développement AR ne domine qu'à t ≳ 10⁷ (AR §4), et les petites valeurs viennent de t petit, où les quatre coefficients se compensent.
- **Calculé (grand balayage, `gap13_fam_twins_B12L5.txt`)** : sur 91 524 familles (106 590 polynômes, B = 12, L ≤ 5), pour tout t ≥ 1, les valeurs |d₂| ≤ 40·1680 sont {1, 14, 15, 22, 24, 25, 26, 35, 36}·1680. Ni 0, ni 2..8, ni 9 : le niveau 9 (n₀ = 2,7·10⁷) vient d'une forme de fraction continue que ces familles ne couvrent pas.

## 7. Bilan

**Réponse à la question.** Le trou 2..8 n'est **pas** un phénomène structurel détectable. Il n'y a aucune congruence, ni forme binaire, ni loi locale (§2, §3). Des trous comparables existent dans les classes fertiles, juste au-dessus de 0 (cousine : 1–6 ; (1,27,27) : 1–230), et chez les jumelles elles-mêmes, 2–8 n'est pas le plus long trou de [0, 40]. Ce qui distingue les jumelles est quantitatif : la densité de d₂/(2n) près de 0 est ≈ 9 fois plus faible (§4).

**Démontré :**
- s = d₂·signe(n) est E-invariant ; le calcul d₂(Ef) = −d₂(f) est vérifié, mais pas redémontré ici.
- Théorème GAP1 : K = ker C̃ est un groupe, et 26 éléments explicites conservent d₂ en tout point.
- La suite infinie x_j = [−8; 1, 6, 2, (1,1,2,1,2,2)ʲ] a d₂ = ±1680 pour tout j.
- |d₂| ≥ 1680 sur les familles [−8; 1, 3, t] et [−8; 1, 6, t], avec le trou 2..8 sur ces familles.
- K est d'indice infini dans Γ′.

**Calculé :**
- énumération complète par E-orbites, identique à S2 (le filtre mod 5 de S2 est vide pour les jumelles) ;
- l'ensemble des niveaux, non stabilisé à 10¹¹ ;
- toutes les congruences permettent 0 et 2..8 ; pas de forme binaire ;
- trous dans les classes fertiles ; densité 9× plus faible près de 0 ;
- 51 quasi-zéros → 2 cœurs sous K₀ ;
- familles AR : {1, 14, 15, …} seulement.

**Négatif :**
- aucune obstruction de résidu ;
- pas de forme binaire ;
- le trou n'est pas spécifique ;
- pas de borne générale près de l'axe ;
- K₀ ne relie pas les deux cœurs du niveau 1.

**Conjecture (inchangée)** : |d₂| ≥ 1680 sur l'orbite de f₁. **Conjecture GAP2** : chaque niveau est une réunion finie de K-orbites (K = ker C̃).

**Piste la plus nette** : décrire K, c'est-à-dire ses générateurs et son lien exact avec les pompes de PU/MK. Le problème devient alors « aucune K-orbite de cœur n'a d₂ = 0 ». Ce n'est pas plus facile tant que les cœurs apparaissent à n arbitrairement grand.

## 8. Fichiers

| Fichier | Rôle |
| --- | --- |
| `gaplib.py` | E et la forme n en coordonnées (z, Y), pour les 6 classes |
| `gap1_levels.py` / `.txt` | niveaux par orbite (données S2) |
| `gap2_enum.py`, `gap2_enum_*.txt`, `gap2_*.json` | énumération complète par E-orbites (n ≤ 10⁹, 6 classes ; jumelles 10¹⁰) |
| `gap2_check.py`, `gap2_check2.py` / `.txt` | identité avec S2 |
| `gap3_firstocc.py` / `.txt` | multiplicités, premier n, croissance du nombre de niveaux |
| `gap4_cong.py` / `.txt` | congruences de s, lois s mod 4 = f(n mod 16) |
| `gap5_forms.py` / `.txt` | test des formes binaires |
| `gap6_control.py` / `.txt` | contrôle : trous et effectifs par classe et par orbite |
| `gap7_dist.py` / `.txt` | loi de r = s/(2n) près de 0 |
| `gap8_nearmiss.py` / `_1e9.txt` | quasi-zéros : fractions continues |
| `gap9_family.py` / `.txt` | familles par répétition de bloc |
| `gap10_sym.py`, `gap10_sym_*.txt`, `gap10_*_K.json` | éléments de K = ker C̃ (jumelles, témoin, (1,4,8,3,5)) |
| `gap11_cores.py`, `gap11help.py`, `gap11_cores_*.txt` | réduction en cœurs |
| `gap13_fam.py`, `gap13_fam_*.txt` | toutes les petites valeurs sur les familles AR, sans borne en t |
| `gap14_proofs.py` / `.txt` | vérifications finies des énoncés démontrés |
