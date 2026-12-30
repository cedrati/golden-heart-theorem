# PR — test prédictif pré-enregistré des critères C1 (B3) et C2 (TP)

*Rapport mis à jour après chaque étape ; état final ci-dessous (§4–§6).*

## 0. Calibrage (calculé, exact)

`p0_calibrate.py` → `p0_calibrate.txt` : C1 recalculé (pari, factorisation complète de Θ) sur les 1 309 classes de `classes.tsv`.
Résultat identique à `B3/s6_candidate.txt` : C1 vrai pour les 2 jumelles (OPEN), 10 stériles (NONE), 0 des 166 fertiles.
En u : C1 ⟺ partie cyclotomique de Θ = Φ₄(u)²Φ₈(u)² (= Φ₂(q)²Φ₄(q)²) et reste non cyclotomique de degré > 0.

## 1. Énumération m ≥ 35

`p1_enumerate.py 35 50` → `p1_classes.tsv`, `p1_enumerate.txt`. Code existant : `classes(m)` (adn.py), les deux conditions via `predict.one` (le même que pour les prédictions 27–34), parité (somme paire ⇒ stérile, Lean `d2_odd`).

Résultat (calculé, exact pour les conditions et Θ) : m = 35 à 50, **2 228 classes**, 2 091 exclues (somme paire 964 ; 1re condition 2 006 ; 2e condition 85 ; les ensembles se recouvrent), **137 survivantes**, toutes de somme impaire. C1 est vrai pour 36 classes, toutes de m = 44, dont **2 survivantes** : (1,1,1,2,1,7,4,1,3) et son miroir (1,1,1,3,1,4,7,1,2) (reste de degré 28). Aucune pour les autres m.

## 2. Prédictions gelées

`PREDICTIONS.md`, écrit par `p2_write_predictions.py` avant toute recherche pour m ≥ 35.
**sha256 = `49d994c83fb3d28d72e2d82ae1735326e72a16d9fba3d9baffbf7650c6d3a535`** (ne plus modifier le fichier).
H1 : 2 classes prédites stériles (m = 44). H2 (plus forte) : les 135 autres prédites fertiles. C2 non calculé (non bon marché).

## 3. Recherche de coïncidences (après le gel)

`p3_search.py` (recherche existante `s3.c`, compilée ici en `./s3`, toutes les rotations du mot, |e| ≤ 3N, deux points modulo 2⁶¹ − 1), puis vérification exacte du point trouvé (`exact.py`, déterminant croisé sur ℚ(u)) et certification par la construction de `certify_exact.py` (`p4_certify.py` → `p4_coincidences.tsv` : nœud s/(−a), fraction b/s, J(A) = ±u^kΣ(B) en polynômes de Laurent exacts).

- **Étape A, N ≤ 13m** (`p3_stageA.jsonl/.txt`) : 134 des 137 survivantes ont une coïncidence (calculé, exact). Plus grand N/m trouvé : 11,2 (m = 45). Non trouvées : (1,2,11,13,2) et son miroir (1,2,13,11,2) de m = 35, et (1,1,5,1,1,5,1,1,5) de m = 42 (le mot (1,1,5) au cube).
- **Étape B, N ≤ 5 000** (`p3_stageB.jsonl/.txt`) : rien pour ces 3 classes.
- **Certification** (`p4_certify.txt`, `p4_coincidences.tsv`) : les 134 points trouvés donnent chacun une coïncidence vérifiée exactement (134/134). Les deux classes prédites stériles par C1 :
  (1,1,1,2,1,7,4,1,3) → nœud 1759/715, fraction 759/1759 (point de départ −8/3, rotation 2) ; miroir (1,1,1,3,1,4,7,1,2) → 1759/679, fraction 635/1759 (point 5/7, rotation 6). **Calculé, exact.**

## 4. Table de confusion (finale)

| | fertile trouvé | rien trouvé |
| --- | --- | --- |
| prédite stérile (C1 vrai) | **2** | 0 |
| prédite fertile (C1 faux, H2) | 132 | 3 (N ≤ 30 000) |

**C1 est falsifié** (calculé, exact) : les deux seules classes survivantes de m ∈ [35, 50] qui le vérifient sont fertiles, avec de petits points de départ (N = 3 et 7). Le critère sur-ajusté de B3 ne prédit rien ; il était, comme annoncé, une coïncidence de m = 28 et 32.
- **Étape C, 5 000 < N ≤ 30 000** (`p3_stageC.jsonl/.txt`) : toujours rien pour les 3 classes. Candidats testés au total (toutes rotations) : ≈ 1,17·10⁸ pour chacune des deux classes de m = 35 ; ≈ 2,64·10⁸ pour celle de m = 42.

Lecture de H2 (« deux conditions + C1 faux ⇒ fertile ») : 132/135 confirmées, 3 ouvertes. H2 n'est pas falsifiée (rien trouvé n'est pas une preuve de stérilité), mais elle n'est pas confirmée non plus. H1/C1 est falsifié par 2 contre-exemples exacts.

## 5. Nouvelles « jumelles » (calculé, dans les bornes ; leur stérilité est une **conjecture**)

| m | classe | tests locaux passés | recherche |
| --- | --- | --- | --- |
| 35 | (1,2,11,13,2) | parité (somme 29, impaire), 1re et 2e conditions | rien pour N ≤ 30 000 ≈ 857·m, \|e\| ≤ 3N, 5 rotations |
| 35 | (1,2,13,11,2) (miroir) | idem | idem |
| 42 | (1,1,5,1,1,5,1,1,5) = (1,1,5)³ | parité (somme 21), 1re et 2e conditions | rien pour N ≤ 30 000 ≈ 714·m, 9 rotations |

- Comme pour m = 28, une classe et son miroir ont le même statut (observation). La paire de m = 35 a la même forme que les jumelles de m = 28 : cinq lettres, deux grandes et consécutives (11,13 contre 9,11), trois petites. Pour m = 35, c'est aussi la survivante de plus grand reste non cyclotomique de Θ (48, contre ≤ 24 pour les autres) ; à m = 28 les jumelles avaient aussi le plus grand (36). **Observation après coup, non pré-enregistrée** : ne pas en faire un critère sans nouveau test.
- La classe de m = 42 est une puissance : E = E₁³ avec E₁ = E₀(1,1,5), de trace −12 (pas une classe elle-même, 12 n'est pas un carré). Sa période (1,1,5) est primitive ; une classe-puissance parmi les survivantes est inhabituelle (observation).
- Tests locaux **non refaits** ici pour ces 3 classes : jets en u = 1 (`jet.c`), corps finis (`ff*.py`), loi modulo p de d₂, recherche lointaine par d₂ (S2). Ce sont les prochains pas naturels (S2 adapté à m = 35 et 42 serait le test fort).
- Bilan m ≤ 50 (calculé) : les deux conditions sont passées par 168 classes pour m ≤ 34 et 137 pour 35 ≤ m ≤ 50 ; 166 + 134 = 300 sont fertiles, 2 + 3 = 5 restent ouvertes.

## 6. C2 (TP), non testé

Non calculé : il demande, pour chaque classe, les orbites de d₂ jusqu'à |n| ≈ 10⁸ (≈ 12 min par classe selon TP) puis le profil le long de l'axe. Rien n'est affirmé sur C2. Il pourrait maintenant être testé à l'aveugle sur les 3 nouvelles ouvertes et sur quelques fertiles de m = 35, 42 et 44, en gelant d'abord le seuil 0,06.

## 7. Statut des affirmations

- **Théorèmes Lean (existants)** : parité ⇒ stérile ; les deux conditions sont nécessaires.
- **Calculé, exact** : énumération, conditions, Θ et sa factorisation, C1 ; 134 coïncidences certifiées (J(A) = ±u^kΣ(B)).
- **Calculé, dans les bornes** : aucune coïncidence pour les 3 classes ouvertes avec N ≤ 30 000, |e| ≤ 3N (recherche modulo 2⁶¹ − 1 en deux points : un faux négatif est exclu, un faux positif aurait été rejeté par la vérification exacte).
- **Conjecture** : ces 3 classes sont stériles. **Négatif** : C1 réfuté.

## 8. Fichiers

`prlib.py` (enveloppe du code existant + Θ en pari), `p0_calibrate.py/.txt`, `p1_enumerate.py/.txt`, `p1_classes.tsv` (2 228 classes), `p2_write_predictions.py`, `PREDICTIONS.md` (gelé, sha256 ci-dessus), `p3_search.py`, `p3_stage{A,B,C}.jsonl/.txt`, `exact.py`, `p4_certify.py/.txt`, `p4_coincidences.tsv`. `./s3` (binaire supprimé) : `gcc -O3 -o s3 ../../10-first-seeds/s3.c` avant `p3_search.py`.
