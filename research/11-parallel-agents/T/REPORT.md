# Piste T : relation arithmétique entre a et b, et recherche d'obstruction pour d₂ = 0

Agent T, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier et importent `../K` (lui-même `../C`).
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Notations :
- m et t = tr E − 2 ; jumelles : m = 28, t = −786 ;
- f = (e, N), f′ = σ·(E − I)f/m, avec σ = ±1 qui vient de la normalisation de `cprime` ;
- A et B sont ceux de K, de première colonne commune en bas : n = det(f′, f).

## 1. La relation (question 1)

**Théorème T1 (démontré, preuve écrite).**

(i) A·e₁ − B·e₁ = σ·m·e₁. Autrement dit, A₁₁ = B₁₁ + σm et A₂₁ = B₂₁ = n.

(ii) On pose Y = σ·B₁₁ mod n. Alors m²·(mY² − tY + m) ≡ 0 (mod n). Si pgcd(m, n) = 1, cela donne **mY² − tY + m ≡ 0, soit Y + Y⁻¹ ≡ t/m (mod n)**.

(iii) Au signe près (S₂₂ est pair), **b ≡ Y et a ≡ Y + m (mod n)**. De façon équivalente, **a ≡ λ·b**, où λ est la valeur propre de E (mod n) sur la droite de f′ : on a Y ≡ m/(λ − 1) et a ≡ mλ/(λ − 1).

*Preuve.*
- (i) On a ST·e₁ = e₂. La 2ᵉ colonne de g̃_c vaut (N, e). Comme h = EW, on obtient h·g̃_c·ST·e₁ = E·f.
- Donc A·e₁ = g_{c′}⁻¹·E·f et B·e₁ = g_{c′}⁻¹·f. La différence vaut g_{c′}⁻¹·(E − I)f = σm·g_{c′}⁻¹f′ = σm·e₁.
- (ii) On écrit f = B₁₁·f′ + n·g_{c′}e₂, donc f ≡ B₁₁·f′ (mod n).
- On applique A = E − I : σm·f′ = A·f ≡ B₁₁·A·f′. Donc (B₁₁·A − σm·I)·f′ ≡ 0.
- Comme f′ est primitif, det(B₁₁·A − σm·I) ≡ 0. Ce déterminant vaut m²·B₁₁² − σm·t·B₁₁ + m². ∎

**Contrôles (calculé, `T4_relation.py`, `T5_clean.py`).**
- Relation vérifiée sur tous les c avec N ≤ 30 : jumelles, (1,3,3), (1,2,2), (3,3,3), (1,1,7), (2,2,5,5,5). 0 échec.
- On a toujours trouvé pgcd(m, n) = 1 (calculé).
- d₂ recalculé à partir de (n, Y) coïncide avec la formule de K. 0 désaccord.

**Conséquence (démontré).** d₂ ne dépend que de (n, Y, ε). Les 2,2 millions d'orbites se projettent donc sur un ensemble bien plus petit de couples (n, Y). On en compte 104 avec n ≤ 20 000 (calculé).

## 2. L'équation à une variable (question 2)

On pose C(n, x) = Σ_{k=1}^{n−1} csc²(πk/n)·csc²(πkx/n) et I(x) = 36n⁴·S₂₂(x, n) ∈ ℤ.

**Démontré, à partir des formules calculées de K** :

  **d₂ = 0 ⟺ C(n, Y) − C(n, Y + m) = 4(n² − 1)/15 ⟺ I(Y) − I(Y + m) = 12n(n² − 1)/5,** avec mY² − tY + m ≡ 0 (mod n).

Pour les jumelles, cela s'écrit : 28Y² + 786Y + 28 ≡ 0 (mod n) et a = Y + 28.

**La relation (m, t) ne suffit pas à caractériser la classe (calculé, `T8_classes.py`).** (2,2,5,5,5) a **les mêmes** m = 28 et t = −786 que les jumelles, et elle est fertile.

Ce qui distingue les classes, c'est la classe d'équivalence de la forme [n, 2mY − t, ·], de discriminant t² − 4m² = 614 660 :
- toutes les jumelles tombent dans la classe de **[−560, 590, 119]** ;
- (2,2,5,5,5) tombe dans celle de [−313, 472, 313] ;
- le discriminant compte 44 classes de couples (n, Y).

L'énoncé exact est donc : **d₂ = 0 pour les jumelles ⟺ il existe une représentation (n, Y) dans la classe de [−560, 590, 119] qui vérifie l'équation C.** L'équivalence « classe ⟺ admissible » est une **conjecture** : l'implication ⇒ est calculée, la réciproque n'est pas vérifiée.

## 3. Obstructions cherchées (question 3)

**Congruence mod n² (calculé : 61 658 tests, 0 échec, n ≤ 700 premier à 30).** On a :

  I(x) ≡ −(3/5)·n·(x² + x⁻²) (mod n²).

C'est l'analogue de 12n·s(x, n) ≡ x + x⁻¹ pour les sommes de Dedekind (Jabuka–Robins–Wang). Elle donne la condition nécessaire (Y² + Y⁻²) − (a² + a⁻²) ≡ 4 (mod n).

**Négatif.** Cette condition est **identiquement satisfaisable** sous la relation T1. Le résultant vaut 0 pour (m, t) = (28, −786), (4, −18), (3, −11) et (6, −38) (`T15_resultant.py`). Il n'y a donc aucune obstruction à ce niveau, ce qui est cohérent avec B (pas d'obstruction p-adique).

Au niveau mod n³, le reste n'est pas un polynôme de Laurent de degré ≤ 8 en x (`T16_mod_n3.py`). Le test est non concluant, car le relèvement de x⁻¹ est arbitraire.

**Franz / Reidemeister.** Dans aucun cas rencontré (jumelles et classes fertiles) on n'a L(n, a) ≅ L(n, b), c'est-à-dire a ≢ ±b^{±1} (calculé). De toute façon, Franz porte sur la torsion *complète* : une égalité ou une différence d'**un seul** scalaire 𝒯 n'est pas contrainte par Franz, et l'indépendance de Franz ne donne rien ici (argument écrit, pas un théorème). Girstmair (arXiv:2102.06374, « On the equality of Dedekind sums ») traite s(a, n) = s(b, n), c'est-à-dire une différence nulle et non une différence prescrite. Je n'ai pas trouvé d'analogue pour S₂₂ avec une cible non nulle.

**Positivité et taille (calculé, `T10_relaxed_big.py`).** On pose r = |d₂|/(2n − 2/n) ; pour les jumelles avec n ≤ 20 000, r prend les deux signes (43 positifs, 61 négatifs).
- La médiane de |r| vaut 8,8. Seuls 2,9 % des couples ont |r| < 1, et le minimum est 0,43 (n = 15 989).
- **Négatif** : il n'y a pas d'obstruction de signe. La cible (de l'ordre de n²) est minuscule devant C (de l'ordre de n⁴), donc il n'y a pas non plus d'obstruction de taille. La rareté n'est qu'heuristique.

## 4. Comparaison avec les classes fertiles (question 4) : le résultat principal

**Calculé (`T6_fertile.py`).** Dans les classes (1,3,3), (1,2,2), (3,3,3) et (2,2,5,5,5) avec N ≤ 30, **tous** les zéros de d₂ (162 cas) sont des D_c ≡ 0, c'est-à-dire des coïncidences polynomiales complètes Σ(b/n) = ±u^k·J(a/n). Aucun d'eux n'a L(n, a) ≅ L(n, b).

**Recensement sans contrainte de classe (calculé, `T7_census.py`, `T11`, `T13`).** On cherche toutes les paires d'unités (a, b) mod n qui vérifient l'équation C :

| Plage de n | Paires | Coïncidences polynomiales | Solutions « accidentelles » |
| --- | --- | --- | --- |
| n ≤ 150 | 37 | 37 | 0 |
| n ≤ 600 | 176 | 162 | 14, toutes avec n composé |
| n premier, 601 à 2500 | 247 | 232 | 15, dès n = 601 (premier) |

Les solutions accidentelles **existent donc**. Elles ne s'expliquent pas diviseur par diviseur via n² − 1 = Σ_{d|n, d>1} J₂(d) (`T12_divisors.py`).

**Problème relâché à (m, t) = (28, −786) (calculé, n ≤ 20 000, toutes les racines Y).**
- Il y a 7 solutions. Ce sont **toutes des coïncidences polynomiales**, réparties dans les classes FE, [−629, …] et [−109, …].
- Il n'y en a **aucune** dans la classe des jumelles.

**Conjecture T2.** Dans une classe fixée (m, t, classe de forme), d₂ = 0 n'arrive que par coïncidence polynomiale D_c ≡ 0. La non-annulation pour les jumelles se ramènerait alors à « pas de D_c ≡ 0 », ce qui est un énoncé de nature combinatoire, du type Kogiso–Wakui / MGO. Mais le recensement général montre que l'équation scalaire seule **admet** des solutions accidentelles. Il n'existe donc **aucune** obstruction purement « somme de cosécantes » valable pour tout (a, b). Une preuve devra utiliser la structure de la classe.

## Résumé (10 lignes)

1. (Démontré) On a A·e₁ − B·e₁ = ±m·e₁. Donc a ≡ b + m (mod n), avec b + b⁻¹ ≡ (tr E − 2)/m, soit a ≡ λ·b où λ est la valeur propre de E mod n.
2. (Démontré à partir de K) Pour les jumelles, d₂ = 0 ⟺ C(n, Y) − C(n, Y + 28) = 4(n² − 1)/15 avec 28Y² + 786Y + 28 ≡ 0 (mod n). d₂ ne dépend que de (n, Y).
3. (Calculé) (m, t) ne caractérise pas la classe : (2,2,5,5,5), qui est fertile, a les mêmes m et t. C'est la classe de forme [n, 2mY − t, ·] de discriminant 614 660 qui distingue (jumelles : [−560, 590, 119]).
4. (Calculé) On a I(x) ≡ −(3/5)n(x² + x⁻²) (mod n²). Mais la condition induite est automatiquement satisfaite (résultant nul) : pas d'obstruction mod n².
5. (Calculé) Pas d'obstruction de signe (r prend les deux signes) ; la seule petitesse est statistique (médiane |r| ≈ 9, min 0,43).
6. (Argument) Franz et Girstmair ne s'appliquent pas : on a un seul scalaire, une cible non nulle, et L(n, a) ≇ L(n, b) partout.
7. (Calculé) Dans les classes fertiles, tous les zéros observés sont des coïncidences polynomiales D_c ≡ 0.
8. (Calculé) Sans contrainte de classe, l'équation C a des solutions accidentelles (14 pour n ≤ 600 ; 15 pour n premier entre 601 et 2500). Aucune obstruction universelle n'est donc possible.
9. (Calculé) Problème relâché (28, −786) avec n ≤ 20 000 : 7 solutions, toutes des coïncidences, aucune dans la classe des jumelles.
10. (Conjecture) Dans une classe fixée, d₂ = 0 ⇒ D_c ≡ 0. La piste prometteuse est donc combinatoire (absence de coïncidence pour les jumelles), pas analytique.
