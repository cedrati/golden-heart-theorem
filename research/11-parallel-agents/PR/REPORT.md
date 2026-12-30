# PR — test prédictif pré-enregistré des critères C1 (B3) et C2 (TP)

*Rapport mis à jour après chaque étape (en cours).*

## 0. Calibrage (calculé, exact)

`p0_calibrate.py` → `p0_calibrate.txt` : C1 recalculé (pari, factorisation complète de Θ) sur les 1 309 classes de `classes.tsv`.
Résultat identique à `B3/s6_candidate.txt` : C1 vrai pour les 2 jumelles (OPEN), 10 stériles (NONE), 0 des 166 fertiles.
En u : C1 ⟺ partie cyclotomique de Θ = Φ₄(u)²Φ₈(u)² (= Φ₂(q)²Φ₄(q)²) et reste non cyclotomique de degré > 0.

## 1. Énumération m ≥ 35 (en cours)

`p1_enumerate.py 35 50` → `p1_classes.tsv`, `p1_enumerate.txt`. Code existant : `classes(m)` (adn.py), les deux conditions via `predict.one` (le même que pour les prédictions 27–34), parité (somme paire ⇒ stérile, Lean `d2_odd`).

Résultat (calculé, exact pour les conditions et Θ) : m = 35 à 50, **2 228 classes**, 2 091 exclues (somme paire 964 ; 1re condition 2 006 ; 2e condition 85 ; les ensembles se recouvrent), **137 survivantes**, toutes de somme impaire. C1 est vrai pour 36 classes, toutes de m = 44, dont **2 survivantes** : (1,1,1,2,1,7,4,1,3) et son miroir (1,1,1,3,1,4,7,1,2) (reste de degré 28). Aucune pour les autres m.

## 2. Prédictions gelées

`PREDICTIONS.md`, écrit par `p2_write_predictions.py` avant toute recherche pour m ≥ 35.
**sha256 = `49d994c83fb3d28d72e2d82ae1735326e72a16d9fba3d9baffbf7650c6d3a535`** (ne plus modifier le fichier).
H1 : 2 classes prédites stériles (m = 44). H2 (plus forte) : les 135 autres prédites fertiles. C2 non calculé (non bon marché).
