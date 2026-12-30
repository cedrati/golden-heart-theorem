# Piste QC : la forme quadratique propre à chaque classe (travail inachevé)

**Statut : inachevé. Suite et vérification dans [`QC2/`](../QC2/REPORT.md)**, qui confirme la séparation modulo 32 et 49 mais montre qu'elle ne donne aucune obstruction.

**Statut d'origine : inachevé.** L'agent a été arrêté le 30/12/2026 vers 9 h 21, avant d'écrire son rapport. Les scripts et leurs sorties sont publiés tels quels. La session principale a seulement relu les sorties et rédigé ce résumé, sans les recalculer. **Rien ici n'est démontré** : ce sont des observations calculées, à confirmer.

Les 6 classes de m = 28 : jumelles `jum` (1,9,11,2,2) et `mir` (1,2,2,11,9) ; classes fertiles `cous` (2,2,5,5,5), `tem` (1,1,1,2,1,2,1,2,6), `c1483` (1,4,8,3,5) et `c1538` (1,5,3,8,4). D'après l'agent MU, d₂ = Y²[H(x) + Q_cl(x,1)], avec le même H pour toutes.

## Ce que disent les sorties (calculé, non revérifié)

- `qc1_affine` : la décomposition d₂ = Y²[H + Q_cl] tient pour les 6 classes (0 échec). Q_cl n'est définie qu'à une action affine près, Q ↦ Q|g + r_g, et les r_g sont divisibles par 140. Selon le représentant, Q_cl peut être définie ou indéfinie : **le signe de Q_cl n'est donc pas un invariant**.
- `qc2_orbits` : on réduit Q_cl modulo M et on regarde son orbite sous cette action. Pour M = 3, 4, 8, 9, 11, 13, 16 et 27, les jumelles sont dans la même orbite que des classes fertiles. Pour **M = 32** et **M = 49**, les jumelles sont dans une orbite à part, sans aucune classe fertile. C'est un invariant qui distingue les jumelles, mais ce n'est pas encore une obstruction (voir `qc8`).
- `qc3_residues` et `qc6_twoadic` : sur chaque orbite des jumelles, la valeur 0 est atteinte modulo 2ᵏ (k ≤ 15 au moins), modulo 9, 27, 25, 125, et modulo 49 et 343 sur l'orbite t = ±2. **Aucune congruence n'interdit d₂ = 0** pour ces modules (négatif).
- `qc5_zeros` : 277 826 points (Y < 200). Jumelles : 0 zéro, min |d₂| = 1680. Classes fertiles : 2 à 5 zéros chacune, dont la liste est donnée avec leur fraction continue.
- `qc7_cusp` : en chaque zéro x₀ d'une classe fertile, Q_cl est fixée par un élément parabolique attaché à x₀ (13 zéros sur 13). C'est la version « forme quadratique » du critère du sol de l'agent Z.
- `qc8_soilobs` : un test d'obstruction exact modulo M, construit sur `qc7`. Pour M = 3, 4, 5, 8, 9, 16, 25, 27, 32 et 64, il n'exclut aucune orbite. Pour M = 7, 21, 28, 35, 49 et 56, il retrouve seulement la loi modulo 7 (orbites t = 2, 5 pour les jumelles). **Mais la classe fertile `cous` a exactement les mêmes orbites permises que les jumelles** : ce test ne les sépare donc pas (négatif).
- `qc9_E2` : E² agit sur Q_cl comme un élément du groupe (trace 614 658), pour les 6 classes : cohérent avec le miroir.
- `qc4_allclasses` : la même décomposition pour d'autres classes de m = 28 (stériles, fertiles et ouvertes) ; 0 échec là où elle s'applique, et pour 3 classes le calcul de Smith échoue.

## Ce qui reste à faire

Comprendre pourquoi l'orbite de Q_cl modulo 32 et modulo 49 sépare les jumelles des quatre classes fertiles, alors que le test d'obstruction de `qc8` ne voit rien à ces modules. Soit cet invariant est sans rapport avec les zéros, soit le test de `qc8` est trop faible.
