# Piste MU : la piste Murakami (sommes de Dedekind généralisées, limites radiales d'intégrales d'Eichler)

Agent MU, 30/12/2026. Rien n'est commité. Scripts dans ce dossier ; `mulib.py` importe `../MF/mflib.py` (qui importe `../W`, `../C`).
Étiquettes : **démontré (preuve écrite)**, **calculé** (exact en `Fraction`, dans les bornes dites), **calculé numériquement** (flottants, précision dite), **conjecture**, **interprétation**.
Jumelles (1,9,11,2,2), V = (−317, −127; 5, 2) (V de B), V f = (14z, Y), x = z/Y. f₁ = (−5, 17) ↦ (z, Y) = (−41, 9), x₁ = −41/9.

## 0. Réponse courte

- La piste Murakami **s'applique telle quelle** et donne une écriture propre : d₂ = Y²·G(x), où G est (au polynôme près) la partie imaginaire de la limite radiale de l'intégrale d'Eichler d'une série d'Eisenstein F de poids 4, sans pôle exactement aux points admissibles. La réciprocité est une formule de type Rademacher explicite. Tout cela est vérifié exactement.
- **Aucune minoration n'en sort.** La même fonction H sert pour 6 classes de m = 28, et seule la cible quadratique Q_cl change. Les classes fertiles ont des zéros : la quantique-modularité seule ne peut donc pas exclure d₂ = 0. La non-annulation reste une **conjecture**.

## 1. L'article (vérifié en ligne, arXiv:2602.16159, page abs)

Y. Murakami, *Quantum modularity of signatures in TQFT and generalized Dedekind sums*.
- Pour f de poids k sur Γ, il définit S_f(x) = L̂_f(k−1; x), terme constant du développement radial de l'intégrale d'Eichler.
- Le développement est 𝓔_f(τ) = a₀^{(x)}/((k−1)p^k)·1/(τ−x) + S_f(x) + O(τ−x).
- Réciprocité (Th. 2.2) : (S_f|_{2−k}γ)(x) − S_f(x) = R_{f,γ}(x) − (a₀^{(x)}/p^k)·c/(cx+d), où R_{f,γ} ∈ (cx+d)⁻¹ℂ[x] s'exprime par des L̂_f(j+1; −d/c).
- **Ni borne ni théorème de non-annulation** dans l'article (lu via le résumé de la page ; le PDF n'a pas été lu en entier).

## 2. Formule de Rademacher de poids −2 pour s₃ (`mu1_rademacher.py`, `explore_rad.py`)

On note S3(x) = s₃(h, k) (Dedekind–Apostol, x = h/k réduit, k > 0) et t₂₂(d, c) = Σ_{j mod c} B̄₂(j/c)·B̄₂(dj/c).

**MU1 (calculé, 0 échec sur 223 couples (γ, x) aléatoires, c ≤ 60).** Pour γ = (a, b; c, d) ∈ SL₂(ℤ) avec c > 0, et U = cx + d ≠ 0 :

  U²·S3(γx) − S3(x) = U³/(120c³) + s₃(a,c)·U² − (3/2)·t₂₂(d,c)·U + s₃(d,c) + 1/(120c³U) + c/(40k⁴U).

- La formule a été trouvée par interpolation (`explore_rad.txt`) : le numérateur en U est un quartique, et ses coefficients sont reconnus exactement sur 120 matrices. Elle est ensuite vérifiée sur des tirages indépendants.
- Pour γ = S, elle redonne la réciprocité d'Apostol.
- Le dernier terme est exactement le terme a₀^{(x)}/p^k de Murakami : il dépend du dénominateur k, pas seulement de x.
- **Pas de preuve écrite ici.** C'est l'analogue en poids 4 de la formule Φ(γ) = (a+d)/c − 12 s(d,c), avec les « sommes de Dedekind–Rademacher » s₃ et t₂₂ prises au point −d/c = γ⁻¹∞. Elle devrait se déduire du Th. 2.2 de Murakami, mais cela n'a pas été fait.

## 3. d₂ comme valeur d'une forme quantique-modulaire (`mu1_rademacher.py`, `mu1b_poly.py`)

**Définition.**

  G(x) := 1120·[196·S3(x/14) − S3(14x)] − 10·(2561x³ + 30786x² + 123355x + 165186).

**MU2 (démontré : c'est le théorème B2 de B, réécrit ; calculé 500/500, avec le signe de `mflib.d2`).**
- d₂(f) = Y²·G(z/Y).
- Un point admissible a z et Y premiers entre eux et premiers à 14 (B). Donc x/14 = z/(14Y) et 14x = 14z/Y sont réduits.

**MU3 (démontré à partir de MU1 ; calculé 150 γ × 8 points, 0 échec).**
- Γ′ devient, en coordonnées (z, Y), Γ₀⁰(14) = {(a, b; c, d) : 14 | b, 14 | c}.
- Pour γ dans ce groupe : (cx+d)²·G(γx) − G(x) = r_γ(x), avec

  r_γ(x) = 1120·{196·[s₃(a,14c)U² − (3/2)t₂₂(d,14c)U + s₃(d,14c)] − [s₃(a,c/14)U² − (3/2)t₂₂(d,c/14)U + s₃(d,c/14)]} + Π_γ(x),

  où Π_γ est un polynôme de degré 2 en x, explicite, de dénominateur c³ (`mu1b_poly.txt`).
- Les termes de Murakami c/(40k⁴U) **s'annulent exactement** aux points admissibles : 196·14c/(14Y)⁴ = (c/14)/Y⁴.
- Les pôles 1/(120c³U) se compensent avec ceux de la partie cubique. Le coefficient est 1120·(1/14 − 2744)/120 = −25610 = −10·2561.
- r_γ est donc un polynôme de degré ≤ 2 (calculé), et Y²·r_γ(z/Y) = C̃_{γ′}(f), le cocycle de MF (calculé, 0 échec).

**Critère explicite (démontré, d'après MF + MU2–MU3).** G(x₁) = −560/27, d₂(f₁) = −1680, et

  **les jumelles sont stériles ⟺ r_γ(−41/9) ≠ 560/27 pour tout γ ∈ Γ₀⁰(14).**

C'est une combinaison de sommes s₃ et t₂₂ prises aux deux pointes conjuguées −d/(14c) et −14d/c, plus un polynôme en (a, c, d).

## 4. Limite radiale de l'intégrale d'Eichler (`mu2_radial.py`, `mu2c_pole.py`)

Notation : Ẽ(τ) = Σ σ₋₃(n)qⁿ (intégrale d'Eichler de E₄ à normalisation près) et F̃(τ) = 196·Ẽ(τ/14) − Ẽ(14τ).

**Niveau 1 (calculé numériquement, écart ≤ 3·10⁻¹² en 4 points).** Pour x = h/k :

  Ẽ(x+it) − ζ(4)/(2πk⁴t) → −ζ(3)/2 − (2π³/3)·i·s₃(h,k).

- Interprétation : la partie réelle est constante. C'est la formule classique Σ' cot(πlh/k)/l³ = −(4π³/3)·s₃(h,k), vérifiée à environ 16 chiffres en 8 points (`mu2b_cot.py`, `mu2b_cot.txt`). Ce n'est pas une preuve, mais elle est classique.

**Pour F̃ (calculé numériquement, en 5 points admissibles dont x₁).**
- Il n'y a pas de pôle aux points admissibles, et la limite vaut 195·(−ζ(3)/2) − (2π³/3)·i·[196·S3(x/14) − S3(14x)]. On en tire :

  **G(x) = −(1680/π³)·Im lim_{t→0⁺} F̃(x+it) − 10·cub(x).**

  À x₁, on retrouve G = −20,740741 = −560/27.
- **Contraste** (calculé numériquement) : en x = 1/14, qui n'est pas admissible, l'ajustement A/t + B log t + C + Dt donne A = −0,012303. La prédiction est −ζ(4)/(28π) = −0,012304. Il y a donc un pôle, et un terme log t, qui vient du pôle double en s = 0 (interprétation).
- Lecture (interprétation) : les points admissibles sont exactement les pointes où F est parabolique. C'est le « vecteur de bord nul aux 6 pointes admissibles » de MF, vu analytiquement.

## 5. Tests sur l'orbite (`mu3_orbit.py`, sortie `mu3_orbit.txt`)

**Balayage (calculé, 317 s).**
- Paramètres : γ ∈ Γ₀⁰(14), c = 14c′, 1 ≤ c′ ≤ 40, |d| ≤ 2500, 3 relèvements de a, soit **214 578 γ**.
- Les points ne sont pas tous distincts : γ et γ·Stab(x₁) donnent le même point. Par exemple, −11/3 revient 3 fois.
- Contrôle : d₂ = −1680 + 81·r_γ(x₁) sur 4 292 γ, 0 échec.

**Résultats (calculé).**
- d₂ est toujours divisible par 1680, et **d₂ = 0 n'apparaît jamais**. min |d₂| = 1680 (k = −1), atteint 4 fois (points −1405/309 et −11/3).
- **Compensation.** On compare |d₂| au plus grand des 4 termes T_a, T_t, T_d, T_pol :
  - T_a, T_t et T_d sont les parties s₃(a,·), t₂₂(d,·) et s₃(d,·), multipliées par 81 ; T_pol est la partie polynomiale ;
  - le rapport descend jusqu'à 5·10⁻⁴ ;
  - les petites valeurs viennent donc d'annulations entre termes de grande taille. C'est ce que W avait vu sur la fraction continue.
- **Motifs de signe testés (négatif).**

  | Hypothèse | Fréquence |
  | --- | --- |
  | signe(d₂) = signe(T_pol) | 99,3 % |
  | signe(d₂) = signe(T_a) | 40 % |
  | signe(d₂) = signe(U) | 64 % |
  | signe(d₂) = −signe(z′) | 30 % |
  | d₂ < 0 | 77 % |

  Aucune règle n'est exacte. Le 99,3 % dit seulement que G est dominé par sa partie cubique quand x n'est pas près d'une pointe non admissible ; les exceptions sont justement les cas de forte compensation.

## 6. Même H, cibles différentes (`mu4_classes.py`, sortie `mu4_classes.txt`)

**MU4 (calculé, 0 échec sur 446 à 507 points par classe, N < 120).** Pour les 6 classes de m = 28 de MF/t5, avec les V et Q_cl de t5 :

  d₂ = Y²·[H(x) + Q_cl(x, 1)], où H(x) = 1120·[196·S3(x/14) − S3(14x)] − 25610·x³

est la **même** fonction pour toutes les classes.
- Toutes les Q_cl sont **définies** : discriminants de −2·10⁹ à −2·10¹³.
- Les deux jumelles n'ont pas de zéro (min |d₂| = 1680).
- Les quatre classes fertiles en ont : 5/2 et −5/26 ; −2/11, 18/13 et −46/99 ; 6/5 et −22/117 ; 5/4.
- Le témoin (1,1,1,2,1,2,1,2,6) a, comme les jumelles, une Q_cl définie négative, de minimum comparable : −Q ≥ 6,4·10⁶, contre 4,7·10⁶ pour les jumelles. **Le signe et la taille de Q_cl ne séparent donc pas** stérile et fertile (calculé).

**Conséquence (démontré, au sens logique).** Toute propriété de G qui ne dépend que de la quantique-modularité vaut aussi pour les classes fertiles, qui ont des zéros. Cela couvre la forme F, la réciprocité MU1/MU3, la régularité aux pointes admissibles et la croissance archimédienne de H. Une telle propriété ne peut donc pas, à elle seule, montrer d₂ ≠ 0. Il faut utiliser la cible précise −Q_tw (ou, de façon équivalente, la constante d₂(f₁) = −1680 sur l'orbite).

## 7. Bilan

**Gagné :**
- la formule de Rademacher de poids −2 pour s₃ (MU1, calculée ; à prouver par Murakami Th. 2.2) ;
- le critère explicite r_γ(−41/9) ≠ 560/27 sur Γ₀⁰(14) ;
- l'identification analytique de G comme limite radiale d'intégrale d'Eichler sans pôle aux pointes admissibles, vérifiée numériquement ;
- la factorisation « H commun + Q_cl » vérifiée en écriture s₃.

**Négatif :**
- pas de minoration, pas de règle de signe, pas de croissance le long des fractions continues : 1680 est atteint à toutes les hauteurs (C, O, et ici c′ jusqu'à 40) ;
- la réciprocité ne sépare pas fertile et stérile (§6).

**Ouvert :**
- d₂ ≠ 0 reste une **conjecture** ;
- une piste non essayée : écrire −Q_tw(x, 1) elle-même comme valeur d'une forme liée à F, par exemple une combinaison de E₄ et d'une série d'Eisenstein à caractère ; on pourrait alors chercher une obstruction de type « valeur de période ≠ valeur de forme quadratique » propre aux jumelles.

## 8. Fichiers

| Fichier | Rôle |
| --- | --- |
| `mulib.py` | s₃ rapide (réciprocité), t₂₂, formule de Rademacher, G, r_γ |
| `explore_rad.py` / `.txt` | exploration : R_γ est un quartique en U |
| `mu1_rademacher.py` / `.txt` | s₃, MU1, MU2, MU3 (contre C̃ de MF), f₁ |
| `mu1b_poly.py` / `.txt` | Π_γ symbolique (sympy) |
| `mu2_radial.py` / `.txt` | limites radiales, niveau 1 et F̃ |
| `mu2b_cot.py` / `.txt` | somme de cotangentes = −(4π³/3)·s₃ |
| `mu2c_pole.py` / `.txt` | pôle en un point non admissible |
| `mu3_orbit.py` / `.txt` | balayage de l'orbite de f₁ (arguments 40 2500), décomposition, signes |
| `mu4_classes.py` / `.txt` | H commun, 6 classes, zéros des classes fertiles |
