# Piste F : groupes de classes, genres, et la cousine (2,2,5,5,5)

Agent F, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils importent `../T` (et donc `../K`, `../C`) et utilisent `cypari2`. PARI/gp n'est pas installé, mais cypari2 l'est.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.

Notations : D = tr²E + 4 = m⁴ + 4 (puisque tr E = −m² et det E = −1). La forme de E = (a b; c d) est [c, d − a, −b], de discriminant D/g², où g est son contenu. La « classe T » est celle de la forme [n, 2mY − t, ·] de l'agent T (t = tr E − 2), de discriminant D.

## 1. Le recensement, vu comme un groupe de classes (tâche 1)

- **Calculé** (`f1_census.py`, sortie `f1_census.tsv`). Pour chacun des 34 m, le nombre de mots est égal à Σ_g h(D/g²). Le recensement contient donc **toutes** les classes de GL₂(ℤ)-conjugaison de polynôme caractéristique x² + m²x − 1 (Latimer–MacDuffee). L'unité λ étant de norme −1, le groupe des classes au sens restreint (« narrow ») est le même que le groupe ordinaire.
- Conséquence : toutes les classes d'un même m ont le même couple (m, tr E). La question « même (m, tr E) » porte donc sur les 1 309 classes, regroupées par m.
- **m = 28** : D = 614 660 = 4·5·73·421. On a 88 mots, dont 44 de contenu 1 (Cl(614 660)) et 44 de contenu 2 (Cl(153 665)). Les deux groupes sont isomorphes à ℤ/22 × ℤ/2, ce qui donne 4 genres.
- Jumelles : contenu 2, coordonnées (17,0) et (5,0). Ce sont deux classes inverses l'une de l'autre, d'ordre 22, hors du genre principal.
- Classes fertiles de m = 28 :
  - (1,27,27) : (11,0), d'ordre 2 ;
  - (2,2,5,5,5) : (0,1), d'ordre 2 ;
  - (1,4,8,3,5) et son miroir : (12,0) et (10,0), d'ordre 11 ;
  - **(1,1,1,2,1,2,1,2,6) et son miroir : (19,0) et (3,0), d'ordre 22, dans le même genre que les jumelles**.

## 2. Ce qui sépare fertile et stérile (tâche 2) : négatif

- **Calculé** (`f2_tclass.py`). Chaque mot donne une seule classe T. Sur les 38 mots de contenu 2 testés (m = 28), on a classe T = ψ(classe de E)·K, où ψ(x, y) = (2x + 11y, x) est un isomorphisme et K = (0,1) est fixe, d'ordre 2. Sur les mots de contenu 2, la classe T n'apporte donc **rien de plus** que la classe de E. Interprétation (**esquisse non rédigée**) : n est la norme d'un idéal 𝔫 de classe [I_E]⁻¹·[𝔪]⁻¹, où 𝔪 est la partie de norme m de (λ − 1). Pour les jumelles, la classe T est d'ordre 11.
- **Démontré (argument écrit)**. Les jumelles et (1,1,1,2,1,2,1,2,6) ont le même ordre (22) et le même genre, tant pour la classe de E que pour la classe T. Aucun invariant qui ne dépend que de l'ordre ou du genre ne peut donc les séparer. Plus généralement, dans ℤ/22 × ℤ/2, un automorphisme envoie l'une sur l'autre : un critère devrait faire intervenir une classe distinguée (classes de premiers, K, …).
- **Calculé** (`f3_stats.py`, 1 309 classes). Aucun invariant testé ne prédit le statut (ordre, ordre ≤ 2, genre principal, classe principale, contenu). Le seul enrichissement concerne les classes ambiguës (ordre ≤ 2) : 66 GIVES sur 215, contre 100 sur 1 094 pour les autres. Il vient de la famille palindromique (1, m−1, m−1).
- **Calculé** (`f6_first_ideal.py`, m ≤ 34). On a testé les 8 premiers (n, Y) de chaque classe T, avec n ≤ 6 000 : aucun zéro de d₂ dans une classe NONE. C'est cohérent avec la conjecture T2 et avec « classe ⇔ admissible ».

## 3. La cousine et les sols (tâche 3)

- **Calculé** (`f5_nY_classes.py`, `f7_rank.py`). Pour les classes fertiles de m = 28, les sols sont les suivants (n ≤ 200 000) :

| Classe | Sols (n, Y) | Rang dans la classe |
| --- | --- | --- |
| (2,2,5,5,5) | (5, 4) seulement | 0 |
| (1,4,8,3,5) | (29, 7) | 0 |
| (1,1,1,2,1,2,1,2,6) | 85, 811, 99 371, 115 051 | 0, 2, 510, 606 |
| (1,27,27) | 40 sols, de 21 169 à 192 079 | à partir du rang 60 |
| Jumelles | **aucune sur 1 036 couples (n, Y)** | — |

- **La cousine est la classe de l'idéal ramifié 𝔭₅** (calculé) : son premier n vaut 5, avec la racine double Y = 4. Sa seule sol, n = 5, est un « accident de petit n ».
- **Démontré (preuve écrite)** : une obstruction de genre existe, mais elle ne touche pas les jumelles.
  - (i) d₂ = 0 ⟺ 5(I(Y) − I(Y + m)) = 12n(n² − 1), avec I ∈ ℤ (formule de K, prouvée par P). Donc **5 | 12n(n² − 1)**, c'est-à-dire n ≡ 0, ±1 (mod 5).
  - (ii) Si 5 ∤ m, alors 5 | D. Par la théorie des genres, tous les n premiers à 5 représentés par une forme de discriminant D ont le même symbole (n/5) = χ₅(classe), car 4a·f = (2ax + by)² − Dy².
  - (iii) Donc **si χ₅ = −1, toute sol vérifie 5 | n**.
  - **Calculé** (`f8_chi5.py`) : les 35 classes GIVES où χ₅ = −1 ont toutes une sol avec 5 | n. Ce taux de 35/35 est un contrôle de (iii), pas une découverte. χ₅ = −1 raréfie les classes fertiles (35 sur 460, contre 83 sur 447 quand χ₅ = +1). La cousine a χ₅ = −1, ce qui explique qu'elle n'ait que 113 couples (n, Y) éligibles au lieu d'environ 1 030.
  - **Les jumelles ont χ₅ = +1** : pas d'obstruction.
- **Négatif (calculé)**, `f9_local.py` et `f9b_local.py`. On a cherché, classe par classe, d'autres modules où R = 5ΔI − 12n(n² − 1) ne s'annule jamais : 8, 16, 32, 9, 27, 25, 125, 49, 343, les premiers de 11 à 47, puis 73 et 421. Avec 211 à 473 tirages, 0 manque seulement pour 421 (et pour 343 avec n ≤ 40 000), ce qui n'est pas significatif : environ 1 occurrence attendue. Les résidus mod 421 et mod 73 sont équirépartis entre résidus et non-résidus quadratiques.

## 4. Bilan (tâche 4)

- **Négatif important (calculé)** : dans une classe fertile, une sol peut apparaître tard. (1,1,1,7,9) (m = 15) n'a sa première sol qu'au rang 270 (n = 56 281), et (1,2,1,6,3,2,2) (m = 25) au rang 16 (n = 5 039). Le fait que les jumelles n'aient aucune sol sur leurs 1 036 premiers couples (n ≤ 200 000) n'est donc qu'une indication modérée.
- **Critère le plus prometteur** : l'obstruction de genre « χ_p = −1 ⇒ p | n », avec p un premier qui divise à la fois D et un dénominateur de la formule de d₂ (seul p = 5 est possible : 2 et 3 ne donnent pas de caractère pour ces D). C'est une **vraie preuve** de stérilité partielle pour les classes où χ₅ = −1, dès qu'on exclut séparément 5 | n. **Elle ne s'applique pas aux jumelles** (χ₅ = +1).
- Une preuve de stérilité par groupe de classes ou par genre seuls est **impossible** pour les jumelles : (1,1,1,2,1,2,1,2,6), qui est fertile, a le même ordre et le même genre.
- d₂ est une fonction de l'idéal 𝔫 = (n, Y) seul. La classe ne fait que restreindre l'ensemble des 𝔫 permis. Il faudrait donc un lien entre d₂(𝔫) et la classe de 𝔫 (par exemple via des valeurs ζ(−1, classe) à la Zagier/Meyer, qui s'écrivent avec des sommes de Dedekind le long du cycle du mot). C'est une **idée non testée**.

## Résumé (10 lignes)

1. (Calculé) Le recensement de chaque m est exactement l'ensemble des classes de conjugaison de E (Σ_g h(D/g²) mots, D = m⁴ + 4) ; pour m = 28, Cl ≅ ℤ/22 × ℤ/2.
2. (Calculé) Jumelles : classes inverses d'ordre 22, hors du genre principal ; cousine : classe d'ordre 2, celle de l'idéal ramifié 𝔭₅.
3. (Calculé) La classe T de l'agent T se déduit de la classe de E (T = ψ(E)·K, 38 mots sur 38) : elle n'apporte rien de nouveau.
4. (Démontré) Ordre et genre ne séparent pas les jumelles de la classe fertile (1,1,1,2,1,2,1,2,6) : pas de critère « groupe de classes / genre » seul.
5. (Calculé) Sur les 1 309 classes, aucun invariant (ordre, genre, principal, contenu) ne prédit GIVES, NONE ou OPEN ; seul un enrichissement des classes ambiguës apparaît.
6. (Démontré) d₂ = 0 ⇒ n ≡ 0, ±1 (mod 5) ; donc, dans une classe où χ₅ = −1, toute sol a 5 | n. C'est la vraie obstruction de genre (35 classes GIVES sur 35 avec χ₅ = −1 la respectent ; la cousine en relève).
7. (Calculé) Les jumelles ont χ₅ = +1 : l'obstruction ne s'applique pas ; on ne trouve aucun autre module interdit (jusqu'à 421).
8. (Calculé) Aucune sol pour les jumelles sur 1 036 couples (n, Y), n ≤ 200 000 ; mais une classe fertile (m = 15) attend le rang 270 : indication modérée seulement.
9. (Calculé) Aucun zéro de d₂ parmi les 8 premiers (n, Y) des classes NONE (m ≤ 34) : cohérent avec T2.
10. (Conjecture/idée) Une preuve devra relier d₂(𝔫) à la classe de 𝔫 (valeurs zêta partielles à la Zagier) ; le genre seul ne suffit pas.

Fichiers : `flib.py`, `f1_census.py` (→ `f1_census.tsv`), `f2_tclass.py` (→ `f2_tclass_28.pkl`), `f3_stats.py`, `f4_soils.py`, `f5_nY_classes.py` (→ `f5_out.txt`), `f6_first_ideal.py` (→ `f6_out.txt`), `f7_rank.py` (→ `f7_m28.txt`, `f7_m25.txt`), `f8_chi5.py`, `f9_local.py`, `f9b_local.py`.
