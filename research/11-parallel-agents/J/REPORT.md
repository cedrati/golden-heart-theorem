# Agent J : test « au centre » en profondeur pour la classe (1,9,11,2,2), m=28

## Verdict
**Les 4 configurations demandées donnent OK.** Aucune exclusion pour (1,9,11,2,2). Comme rien n'a été EXCLU, le contrôle sur les classes fertiles n'était pas obligatoire. Je l'ai quand même fait en (7,4) sur deux d'entre elles (OK, voir plus bas).

| config | méthode | paires (orbite à la cible) | durée (mur, machine chargée) | verdict |
|---|---|---|---|---|
| (a) mod 7, ordre 4 | `lift` avec base (7,2), niveau intermédiaire (7,3), m=30 | 34 588 806 paires énumérées sur la 1re composante bonne (fibre 7^6 = 117 649 au-dessus de chacun des 294 points de base) | 5 s | **ok** |
| (a') idem, exhaustif sur les composantes bonnes, m=200 | `lift … all` | 69 177 612 paires au-dessus des 2 composantes bonnes ; 1 411 788 paires bonnes | 3 min (1 min 46 CPU) | **ok** |
| (b) mod 343, ordre 2 | `lift` avec base (7,2), intermédiaire (49,2), m=30 | fibre 1 058 841 ; 311 299 254 paires sur la composante testée | 32 s (15 s CPU) | **ok** |
| (b') idem en 2 étages | `lift2` avec base (7,2), intermédiaire (49,2) | — | 5 s | **ok** |
| (c) mod 49, ordre 3 | `lift2` avec base (7,2), intermédiaire (49,2), m=30 | F1 = 686, F2 = 11 529 602 (sur la composante 4) | 8 min | **ok** |
| (d1) mod 16, ordre 3 | `jet2` direct, exhaustif | 1 228 800 paires, dont 45 056 bonnes | 2 min 12 (58 s CPU) | **ok** |
| (d2) mod 32, ordre 3 | `lift` avec base (8,3), intermédiaire (16,3), m=40 | 1 572 864 paires sur la composante testée | 9 s | **ok** |

Une paire trouvée appartient vraiment à l'orbite, quelle que soit la complétude du générateur aléatoire. **Un « ok » est donc rigoureux.**

## Outils (dans /tmp/agents/J, je n'ai rien modifié dans /tmp/adn ni dans le dépôt)
- `jet2.c` : `jet.c` avec K≤8, des clés 128 bits (indispensables : 343^8 et 49^12 dépassent 2^64, `jetc` aurait débordé), l'option `all` (compte toutes les paires bonnes) et un affichage de progression.
- `lift.c` : relèvement exact par fibres. On fait un BFS complet au niveau de base, avec des transversales calculées à la précision cible. Les générateurs de Schreier de Stab_base(s) sont réduits à leur action affine sur la fibre π⁻¹(s), puis combinés en m sous-produits aléatoires (Babai). Ensuite on calcule la fibre F(s) par BFS, à partir de tous les « seeds », c'est-à-dire des départs ramenés à la racine de leur composante. Enfin, pour chaque point de base bon p, on teste τ_p·F(s), d'abord au niveau intermédiaire puis à la cible. Les composantes sans point de base bon sont sautées, ce qui est légitime.
- `lift2.c` : deux étages (base → intermédiaire → cible), avec le stabilisateur recalculé au niveau intermédiaire, seed par seed. Il ne sert qu'à prouver un « ok ».
- **Validations** :
  - Les totaux de `lift` coïncident exactement avec le BFS direct de `jet2` : (2,6) 576/64 bonnes, (8,2) 9984/2048, (4,3) 4480/512, (7,2) 14994/588, (16,3) 1 228 800/45 056.
  - `lift` reproduit l'EXCLU de `jetc` sur les classes stériles (784,) et (1,55,13) en (7,2).
  - `lift2` donne ok en (7,4) pour les classes fertiles (1,4,8,3,5) et (2,2,5,5,5).

## Observations structurelles (utiles pour la suite)
- De (7,2) à (7,3), les fibres sont **pleines** : 2401 = 7^4 au-dessus de chaque point. On a |O_3| = 36 000 594 = 14994·2401, et toutes les levées d'un point bon sont bonnes (1 411 788 = 588·2401). Le passage 2→3 n'apporte donc aucune information, ce qui explique les « ok » triviaux à l'ordre 3.
- De (7,3) à (7,4), les fibres ne font plus que **49**, au lieu de 2401. Avec m=200, la probabilité d'avoir une fibre incomplète par échec de Babai est inférieure à 1e-6. L'image de Γ_R n'est donc plus pleine à l'ordre 4, et il ne reste qu'environ 1 levée bonne sur 49 par point bon : la contrainte devient effective, mais elle est satisfaite.
- En 2-adique, les orbites sont petites : (8,3) 68 608 paires, (16,2) 202 752, (16,3) 1 228 800.
- Les 588 points de base bons en (7,2) se trouvent dans **2 composantes seulement** (sur 51).

## Coût
Environ 20 min de CPU cumulé, en `nice -n 19`, un calcul à la fois. Ce total inclut un `jetc` (7,3) que j'ai tué après 6 min : il était trop lent et sans progression visible. Mémoire maximale d'environ 1 Go.

Pistes plus profondes encore faisables avec `lift2` : (7,5), (49,4), (64,3). Le coût est dominé par la taille de F2.
