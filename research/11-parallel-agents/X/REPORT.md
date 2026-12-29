# Piste X : tableau comparatif jumelles / six classes fertiles « lointaines », et la relation miroir exacte

Agent X, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils importent `../C`, `../O`, `../G`, `../H` et `../F` par des chemins relatifs.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Notations :
- c′ = (E − I)f/m est le partenaire de c ;
- S = (0, −1; 1, 0), et le miroir w* est le mot renversé ;
- d(x) est la distance de Farey de x à la bande de l'axe de E (agent H).

## 1. La relation miroir exacte (le résultat principal)

**(a) Démontré (preuve écrite).** Eof(w*) = Eof(w)ᵀ. Renverser un produit de matrices symétriques (c, 1; 1, 0) revient à le transposer.

**(b) Démontré (preuve écrite).** Si det E = −1, alors Eᵀ = −S E⁻¹ S⁻¹ (calcul direct). Comme homographies, Eᵀ est donc conjuguée de E⁻¹ par x ↦ −1/x. La bande de Eᵀ est S·(bande de E), et S préserve la distance de Farey. C'est ce qui fait de la classe miroir la classe inverse.

**(c) Démontré (preuve écrite) : l'admissibilité.**
- On a Eᵀ − I = −S E⁻¹(E + I)S⁻¹.
- Par Cayley–Hamilton, E² = −m²E + I, donc (E + I)(E − I) = −m²E.
- On en tire (Eᵀ − I)(S c′) = −S E⁻¹(E + I)(E − I)f/m = m·S f.
- Donc, si c est admissible pour E, alors **c\* := S·c′ = −1/c′ est admissible pour Eᵀ, et son partenaire est S·c = −1/c**.
- L'application (c, c′) ↦ (S c′, S c) est une involution : elle échange les rôles de c et de c′.
- Attention : c ↦ S c **ne** préserve **pas** l'admissibilité.

**(d) Démontré pour les 15 classes du tableau : D sur le miroir.**
- *Calculé exactement* (`mirror_M.py`, `mirror_M.txt`) : l'identité de matrices de Laurent ρ(S)⁻¹ M_{Eᵀ} ρ(S) = adj(M_E) est vraie pour ces 15 classes et pour (1,2,2), (3). On a aussi ρ(S) = S, de déterminant 1.
- *Preuve écrite, une fois l'identité admise* :
  - on a v_{Sx} = ±u^a ρ(S) v_x, car gmat(Sx) et S·gmat(x) diffèrent de ±T^j, et ρ(T^j)e₁ = u^j e₁ ;
  - on a det(adj(M)x, y) = det(x, My) ;
  - d'où **D\*_{c\*}(u) = ±u^k D_c(u)**, et donc **d₂\*(S c′) = ± d₂(c)**.
- *Calculé* (`mirror.py`, `mirror.txt`, 7 classes × 40 points) : les coefficients coïncident exactement, et le signe normalisé est toujours d₂\* = −d₂.
- Une preuve générale de l'identité, pour toute classe, n'est pas rédigée. La piste : ρ(gᵀ) = ρ(g)ᵀ (calculé sur 30 g, `rho_T.py`) et la règle W ↔ u ↦ 1/u de `Mirror.lean`.

**(e) Conséquences (démontré pour ces classes).**
- Les sols de w* sont exactement les S·c′, où c parcourt les sols de w. Ils ont le même n = |det(c, c′)|, et leurs distances sont échangées : d\*(S c′) = d(c′).
- *Calculé* (`soil_n.txt`, `mirror_dist.txt`) :
  - le sol −101/753 de (1,1,1,9,7), à distance 2, correspond au sol 161/128 de (1,1,1,7,9), avec d(c) = 3, d(c′) = 2 et n = 56 281 ;
  - les paires miroirs de m = 24 ont les mêmes n (122 765 ; 410 765 ; 2 750 035), avec (d, d′) échangés.
- **L'« asymétrie miroir » de H n'en est donc pas une** : H mesurait d(c) et non d(c′). Le bon invariant symétrique est min_sols min(d(c), d(c′)).
- Pour les jumelles, les résultats exacts de H sur w et sur w* disent ensemble qu'aucun sol n'a d(c) ≤ 1 **ni** d(c′) ≤ 1.

**(f) Le « vecteur de compatibilité » (d₂(c), d₂(Ec), d₂(E⁻¹c), d₂(c\*)) est entièrement redondant.**
- d₂(E^{±1}c) = −d₂(c) (`Mirror.lean`).
- d₂(c\*) n'a de sens qu'au point c\* = S c′, et vaut ±d₂(c) par (d). Au point « naïf » S c, il n'est même pas défini, car S c n'est pas admissible en général.
- Le vecteur vaut donc (x, −x, −x, ±x) : il ne reste **aucune** relation non triviale.

## 2. Le tableau comparatif (calculé, `table.py` → `table.txt`)

Légende des colonnes :
- « ordre » : ordre de la classe de la forme de E dans Cl(D/g²), avec g le contenu (même convention que `F/flib.py`) ;
- χ : caractères de genre ;
- « adm » : nombre de sommets admissibles de la bande, par période ;
- pgcd et mod 7 : pgcd des d₂, et résidus de d₂/pgcd mod 7, sur 200 points admissibles (`scan_all.tsv`) ;
- « min d₂ » : min |d₂| sur la couche 0 et sur la couche 1 avec |j| ≤ 60 ;
- dist : (d, d′) du meilleur sol connu, et le plus petit n trouvé.

| classe | m | ordre | χ | rév. | adm | pgcd | mod 7 | min d₂ c0 / c1 | dist, n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **(1,9,11,2,2)** | 28 | 22 | χ₅ = +1, χ₇₃ = χ₄₂₁ = −1 | non | **0** | **240** | **{0, ±1}** | — / 1680 | aucun sol à d ≤ 1 (exact) |
| **(1,2,2,11,9)** | 28 | 22 | idem | non | **0** | 240 | {0, ±1} | — / 1680 | idem (= d′ ≤ 1 pour w) |
| (1,1,1,7,9) | 15 | 4 | χ₁₉₇ = χ₂₅₇ = +1 | non | 2 | 48 | tout | 240 / 288 | (3, 2), n = 56 281 |
| (1,2,1,6,3,2,2) | 25 | 28 | χ₅₇₇ = χ₆₇₇ = −1 | non | 1 | 48 | tout | 48 / 1440 | (3, 2), n = 5 039 |
| (1,1,2,1,6,3,3) | 24 | 6 | χ₅ = +1, χ₅₃ = χ₃₁₃ = −1 | non | 1 | 48 | tout | 48 / 3072 | (4, 4), n = 122 765 |
| (1,1,2,3,4,1,5) | 24 | 42 | idem | non | 1 | 48 | tout | 48 / 288 | (4, 5), n = 410 765 |
| (1,1,3,3,6,1,2) | 24 | 6 | idem | non | 2 | 48 | tout | 48 / 3072 | (4, 4), n = 122 765 |
| (1,1,5,1,4,3,2) | 24 | 42 | idem | non | 1 | 48 | tout | 48 / 288 | (5, 4), n = 410 765 |
| (1,1,1,9,7), miroir | 15 | 4 | +1, +1 | non | 1 | 48 | tout | 240 / 240 | (2, 3), n = 56 281 |
| (1,2,1,2,2,3,6), miroir | 25 | 28 | −1, −1 | non | 1 | 48 | tout | 48 / 48 | (2, 3)\*, n = 5 039 |
| (2,2,5,5,5), cousine | 28 | 2 | χ₅ = −1 | oui | 1 | 48 | {0, ±2} | **0** / 5712 | (0, 0), n = 5 |

\* (2, 3) pour (1,2,1,2,2,3,6) est déduit par la relation miroir à partir du sol −17/5 de (1,2,1,6,3,2,2), qui a (d, d′) = (3, 2). Il n'est pas recalculé.

Autres colonnes demandées :
- **λ**, l'unité (−m² − √D)/2 de norme −1, est la même pour toutes les classes d'un même m (démontré, F). La « classe T » se déduit de la classe de E (calculé, F). Ces deux colonnes n'apportent rien.
- Les quatre classes m = 24 forment **deux paires miroirs** : (1,1,2,1,6,3,3) ↔ (1,1,3,3,6,1,2) et (1,1,2,3,4,1,5) ↔ (1,1,5,1,4,3,2).
- **Aucune** des 11 classes n'a de rotation palindromique, sauf la cousine. Pour un mot cyclique, « réversible » équivaut à « produit de deux palindromes ». Il n'y a pas de structure de Christoffel visible.

## 3. Propriétés « jumelles oui, six lointaines non », testées sur les 1 309 classes (calculé)

Sur les 8 classes, trois propriétés séparent les jumelles des 6 classes lointaines. Aucune ne survit au recensement complet (`scan_all.py`, `conj_test.py`, `G/allclasses.txt`).

| propriété | fertiles (166) | stériles NONE (1 141) | ouvertes |
| --- | --- | --- | --- |
| P1 : aucun sommet admissible dans la bande | 18 | 673 | 2 |
| P2 : pgcd des d₂ = 240 | 91 | 212 | 2 |
| P3 : d₂/pgcd ne prend que 3 résidus mod 7 | 20 | 124 | 2 |
| P1 ∧ P2 ∧ P3 | **2** : (1,1,1,2,1,2,1,2,6) et son miroir | 15 | 2 |

- **Négatif (calculé)** : la conjonction laisse passer la classe fertile (1,1,1,2,1,2,1,2,6). Elle a le même m = 28, le même ordre 22 et le même genre que les jumelles (F), un pgcd de 240, les résidus {0, ±2} mod 7, et elle a un sol à distance 1.
- C'est le vrai « témoin » à opposer aux jumelles, plus proche d'elles que les 6 classes lointaines. Ces dernières diffèrent des jumelles par presque tout (m, pgcd, adm), donc la comparaison à 8 était peu informative.
- **À côté (calculé)** : 103 classes NONE ont un module p ≤ 13 où le résidu 0 de d₂/pgcd n'apparaît jamais (sur 200 points), et aucune classe fertile n'en a. Les jumelles contiennent 0 pour tous les p testés, ce qui confirme B et C.

## Fichiers

- `common.py` ;
- `mirror.py` → `mirror.txt` ; `mirror_M.py` → `mirror_M.txt` ; `rho_T.py` ; `mirror_dist.py` ;
- `table.py` → `table.txt` ;
- `soil_n.py` → `soil_n.txt` ;
- `scan_all.py` → `scan_all.tsv` ;
- `conj_test.py` → `conj_test.txt`.

## Résumé (8 lignes)

1. (Démontré) Le miroir w* a pour matrice Eᵀ = −S E⁻¹ S⁻¹, et c ↦ c\* = −1/c′ envoie les admissibles de w sur ceux de w*, avec partenaire −1/c. C'est une involution qui échange c et c′.
2. (Démontré pour les 15 classes : identité matricielle vérifiée exactement, plus une preuve écrite) D\*_{c\*}(u) = ±u^k D_c(u), donc d₂\*(c\*) = ±d₂(c). Les sols de w* sont les −1/c′, avec le même n et les distances échangées.
3. (Démontré) Le vecteur (d₂(c), d₂(Ec), d₂(E⁻¹c), d₂(c\*)) vaut (x, −x, −x, ±x) : aucune relation non triviale n'en sort.
4. (Calculé) L'« asymétrie miroir » de H s'explique : (1,1,1,7,9) a un sol avec d(c) = 3 et d(c′) = 2 (n = 56 281), qui donne le sol de (1,1,1,9,7) à distance 2.
5. (Calculé exactement, H plus le point 2) Les jumelles n'ont aucun sol avec min(d(c), d(c′)) ≤ 1 ; pour les 6 classes lointaines, ce minimum vaut 2 (deux paires) ou 4 (meilleur connu, m = 24).
6. (Calculé) Sur les 8 classes, trois propriétés séparent : pas de sommet admissible dans la bande, pgcd(d₂) = 240, et seulement 3 résidus mod 7.
7. (Calculé, négatif) Sur les 1 309 classes, leur conjonction est vraie pour 2 classes fertiles, (1,1,1,2,1,2,1,2,6) et son miroir (même m, même ordre, même genre, avec un sol à distance 1), et pour 15 classes NONE : elle ne sépare rien.
8. (Conjecture de travail) Le bon témoin des jumelles est (1,1,1,2,1,2,1,2,6), et non les 6 classes lointaines. Une propriété séparatrice devra distinguer ces deux classes de m = 28, que ni le genre, ni l'ordre, ni le pgcd, ni la bande ne distinguent.
