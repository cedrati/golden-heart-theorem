# Agent E2 : parité de d₂, type de E mod 2 (pair / impair / neutre)

Agent E2, 29/12/2026. Rien n'est commité. Étiquettes : **démontré en Lean**, **démontré (preuve écrite)**, **calculé**, **conjecture**.

## 0. En bref

- **Théorème principal (démontré, preuve écrite + vérification finie ; le noyau fini est démontré en Lean).** Si la somme du mot est paire (E mod 2 est une involution), alors d₂(c) est **impair** pour tout c admissible. Il n'y a donc aucune coïncidence : les **571 classes sont stériles**. L'énoncé vaut pour toute matrice E ∈ GL₂(ℤ) avec det E = −1, tr E = −m² et E mod 2 involution, sans borne sur a − b.
- **Compagnon (même statut).** Si la somme est impaire, alors **4 | d₂**.
- **Calculé.** Sur tous les points testés à somme impaire, on a même **16 | d₂**. Cela reste une conjecture.
- **Neutre / jumelles (démontré + calculé).** Aucun invariant 2-adique de E ne sépare les jumelles : toute la 2-adique de E est fonction de m, et 6 classes fertiles neutres ont aussi m = 28. Le pgcd de d₂ ne les sépare pas non plus (240 pour les jumelles comme pour 5 de ces 6 classes).

## 1. Type de E mod 2 (démontré, preuve écrite)

- det(q,1;1,0) = −1, et det E = (−1)^L = −1, donc la longueur L du mot est impaire.
- Mod 2, (q,1;1,0) vaut W (transposition de S₃) si q est pair, et R (3-cycle) si q est impair. La signature de E̅ vaut donc (−1)^{#pairs} = (−1)^{L − #impairs}. Ainsi E̅ est une involution ⟺ le nombre d'entrées impaires est pair ⟺ la somme est paire.
- Parmi les permutations paires, on a tr E̅ = −m² ≡ m (mod 2). E̅ = I ⟺ m pair ; E̅ d'ordre 3 ⟺ m impair.
- Effectifs (calculé, `census.txt`) : 571 involutions, 367 neutres, 371 d'ordre 3.

## 2. Preuve du théorème de parité

**(a) Réduction (démontré, preuve écrite).** On pose R₂ = ℤ[u^±]/(2,(u−1)³) ≅ 𝔽₂[x]/x³, avec u = 1 + x.
- D_c = (u−1)²Q (agent C), donc D_c ≡ x²·Q(1) dans R₂ : **d₂ mod 2 est le coefficient de x² de D̄_c**.
- Le choix du relevé g_c et le signe de c′ ne multiplient D_c que par ±u^k, ce qui est sans effet ici.

**(b) Factorisation (démontré, preuve écrite).**
- La table φ : SL₂(ℤ/4) → GL₂(R₂) (48 entrées) est un morphisme. On a φ(T̄) = (u,1;0,u⁻¹) = ρ̄(T) et φ(S̄) = (0,1;1,0) = ρ̄(S) (**démontré en Lean** : `phi_hom`, `phi_T`, `phi_S`).
- ρ est un morphisme (agent P, §1a). Les deux morphismes ρ̄ et φ∘(mod 4) coïncident donc sur S et T, d'où **ρ̄(g) = φ(g mod 4)**.
- Conséquence : D̄_c ne dépend que de (E mod 4, f mod 4, f′ mod 4). Le noyau de φ est {±I}.

**(c) Relations (démontré, preuve écrite).** On pose A = E − I. Cayley–Hamilton avec det E = −1 et tr E = −m² donne A² + (m²+2)A + m²I = 0. Avec Af = m f′, on obtient **Af′ = −m f − (m²+2) f′**. Sans cette seconde relation, la vérification mod 4 échoue sur des données non réalisables (`mod4.py`, première version).

**(d) Vérification finie (démontré en Lean : `E2.core`, `E2Parity.lean`).**
- Champ : toutes les données mod 4 (E, m, f, f′) avec det E ≡ −1, tr E ≡ −m², f et f′ primitifs, et les deux relations ci-dessus.
- Résultat : D̄ = x² si E̅ est une involution, et D̄ = 0 sinon.
- Compilation : exit 0, 0 erreur, axiomes [propext, Classical.choice], aucun sorryAx. La preuve passe par `decide +kernel`, en 2 min environ.
- La même table est obtenue en Python (`mod4.txt`).

Il en découle d₂ impair pour le type involution, et d₂ pair pour les autres types.

**(e) 4 | d₂ si la somme est impaire (démontré, preuve écrite + calcul exhaustif fini, Python seulement).**
- Même méthode, dans ℤ/4[x]/x³.
- ρ mod (4,(u−1)³) se factorise par SL₂(ℤ/8) : le BFS est cohérent sur les 384 éléments.
- Toutes les données mod 8 donnent D̄ = 0 pour les types neutre et ordre 3, et D̄ = ±x² pour le type involution (`mod8_q4_N8.txt`).

**Ce qui manque pour une preuve entièrement Lean.**
1. Un morphisme d'anneaux π : ℤ[u^±] → R₂, avec R₂ comme type CommRing à 8 éléments.
2. Le lemme π∘rep = φ∘(m mod 4), par `FreeGroup.ext_hom` à partir de `phi_hom`, `phi_T` et `phi_S`.
3. Le lemme π(DL h g g′) = `Dbar`(…), via `DL_map`.
4. π((U−1)²Q) = x²·(evL Q mod 2), avec `factor_unique`.
5. La dérivation des deux relations mod 4 à partir de E = m h·W.

Estimation : 200 à 400 lignes. Ce n'est pas fait.

## 3. Contrôles (calculé)

- **Recensement complet** (`census.py`) : les 1 309 classes, 40 points admissibles chacune, d₂ calculé par `O/fastd2.py`. Résultats :
  - type involution : 22 840 points, d₂ ≡ 1 ou 3 mod 4, **jamais pair** ;
  - neutre et ordre 3 : 29 520 points, **tous ≡ 0 mod 4** ;
  - 0 violation.
- **Contrôle indépendant** (`crosscheck.py`) : 480 points, D_c exact (polynôme de Laurent de `C/lib.py`). Accord total à la fois avec fastd2 et avec la prédiction de la table mod 4.
- **Somme impaire, valuation** : v₂(d₂) ≥ 4 sur les 29 254 valeurs non nulles. Le minimum 4 est atteint. 266 valeurs sont nulles, toutes dans des classes GIVES. Donc 16 | d₂ est **conjecturé** ; seul 4 | d₂ est démontré.

## 4. Type neutre (E ≡ I mod 2), où vivent les jumelles

**Démontré (preuve écrite).**
- E ≢ I mod 4, car det(I + 4X) ≡ 1 ≠ −1 mod 4. Donc B = (E − I)/2 est primitif, non scalaire mod 2.
- Sur ℤ₂, B est donc cyclique, conjugué à la compagne de x² + ((m²+2)/2)·x + m²/4.
- **Toute la classe de conjugaison 2-adique de E (mod 2^k pour tout k) est donc fonction de m seul.** Calculé : mod 4 et mod 8, exactement deux classes, selon que v₂(m) = 1 ou v₂(m) ≥ 2.

**Calculé (`twoadic.txt`), 367 classes neutres.**

| v₂(m) | GIVES | NONE | OPEN |
|---|---|---|---|
| 1 | 30 | 74 | – |
| 2 | 19 | 77 | 2 |
| 3 | 14 | 75 | – |
| 4 | 4 | 8 | – |
| 5 | 11 | 53 | – |

- Les jumelles (m = 28) partagent m = 28 avec **6 classes neutres GIVES** : (1,27,27), (1,4,8,3,5), (1,5,3,8,4), (2,2,5,5,5), (1,1,1,2,1,2,1,2,6), (1,1,1,6,2,1,2,1,2). Donc **aucun invariant 2-adique de E ne peut exclure les jumelles** (démontré, d'après ce qui précède).
- **Pgcd de d₂ sur 40 points :**
  - jumelles : 240 = 2⁴·3·5 ;
  - 5 de ces 6 GIVES : 240 aussi ; la sixième, (2,2,5,5,5) : 48.
  - Dans tout le neutre, v₂(pgcd) = 4 ou 5 sans corrélation avec le statut (v₂ = 5 : 14 GIVES, 31 NONE).
- **Résidus de d₂/2^{v₂(pgcd)} mod 8** : les jumelles atteignent les 8 résidus. Pas d'obstruction 2-adique en vue.

**Conclusion (conjecture de travail).** La 2-adique tranche complètement le cas « pair » (involution) et elle est épuisée sur le cas « neutre ». La séparation des jumelles doit venir d'un autre premier ou d'un invariant non local.

## Fichiers (research/11-parallel-agents/E2/)

`mod4.py`/`mod4.txt` (table mod 4), `mod8.py`/`mod8_q4_N8.txt` (factorisation et 4 | d₂), `E2Parity.lean`/`.txt` (noyau fini en Lean), `census.py`/`census.txt`/`census.pkl`, `crosscheck.py`, `twoadic.py`/`twoadic.txt`/`twoadic.pkl`.
