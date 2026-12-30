# Piste L7 : la loi mod 7 des jumelles, en Lean

Agent L7, 30/12/2026. Rien n'est commité. Aucun fichier existant du dépôt n'a été modifié.

Fichier Lean : `L7Mod7.lean` (≈ 520 lignes, importe `Mirror`). Journal de compilation : `L7Mod7.txt`.

Étiquettes :
- **démontré en Lean** : compilé, exit 0, 0 erreur, aucun `sorryAx`, aucun `native_decide` ;
- **démontré (preuve écrite)** ;
- **calculé**.

Jumelles (1,9,11,2,2) : E = (−575, −232; −518, −209), m = 28, h = EW = (−232, −575; −209, −518).

## 0. En bref

**Théorème (démontré en Lean, `d2_mod7`).** Hypothèses, toutes sur des matrices entières :
- h est un mot avec m(h)·W = E ;
- (c, c′) est admissible : (E − 1) f = 28 f′, avec f = m(g)e₁ et f′ = m(g′)e₁ ;
- D = `DL h g g'` = (u − 1)²·Q.

Conclusion, avec d₂ = Q(1) et **n = det(f′, f)** :

  **d₂ · n ≡ 2 − 4n² (mod 7).**

**Corollaires (démontré en Lean).**
- `d2_mod7_table` : n ≢ 0 (mod 7) toujours ; d₂ ≡ 2n⁻¹ − 4n (mod 7) ; et 7 | d₂ ⟺ n ≡ ±2 (mod 7).
- **`d2_ne_zero_of_mod7`** : si n ≢ ±2 (mod 7), alors d₂ ≠ 0. C'est la conséquence utilisée dans la recherche lointaine.
- `level_mod7` : si d₂ = 240k, alors k ≡ n⁻¹ − 2n (mod 7).
- `lv_table` : cette formule redonne exactement la table de LV (n ≡ 1, …, 6 ↦ k ≡ 6, 0, 6, 1, 0, 1).

**Lien avec B3.** Avec la paramétrisation de B, on a n ≡ −zY = −t (mod 7) (calculé, et vérifié à la main sur les formules de B). La formule devient alors k ≡ 2t − t⁻¹ : c'est la loi B3 de l'agent B.

Notre énoncé ne fait pas l'hypothèse 240 | d₂. Il porte sur d₂ mod 7 directement.

## 1. Étude par ordinateur (calculé)

| Script | Résultat |
| --- | --- |
| `bfs.py`, `ker.py` | ρ̄ = ρ mod (7, (u−1)³) **ne se factorise pas** par SL₂(ℤ/49) : sur 115 248 éléments, il y a 76 939 conflits. L'image de Γ(49) est exactement 1 + x²·sl₂(𝔽₇), un groupe d'ordre 343. Une table φ à la manière d'E2 est donc impossible au niveau 49, et le niveau 343, avec ≈ 4·10⁷ éléments, est hors de portée. |
| `lam.py`, `fit.py`, `fit2.py` | Au premier ordre, sur ℤ, **ρ_u(g) ≡ (1 + xJ)·g·(1 − xJ) (mod x²)**, avec J = (0, 1; −1, 0). Le cocycle vaut exactement C(g) = J(gᵀg − 1) (ajustement exact, résidu nul). Le premier ordre est donc un cobord, et la classe d'Eisenstein n'apparaît qu'en x². |
| `sim.py` | Sur 3000 couples admissibles des jumelles, le coefficient de x² de π₇(D) coïncide avec d₂ mod 7 donné par `fastd2`, et d₂·n ≡ 2 − 4n² : 0 échec. Les coefficients en x⁰ et x¹ sont nuls. |
| `core.py` | Le noyau fini mod 7 : 1764 cas admissibles, 0 échec. |

## 2. Pourquoi le niveau 7 suffit (démontré (preuve écrite), puis démontré en Lean)

Les termes en x² de ρ̄(g)e₁ et de ρ̄(g′)e₁, qui seraient ambigus au niveau 49, ne contribuent pas. Leur contribution au coefficient de x² de D̄ est :

  det((E−1)δ, f′) + det((E−1)f, ε)

- Le second terme est nul car (E − 1)f = 28f′ ≡ 0 (mod 7).
- Le premier terme est nul car l'image de E − 1 mod 7 est la droite propre −1, qui contient f′. En effet, (E + 1)f′ ≡ 0 par Cayley–Hamilton, avec tr E = −784 et det E = −1.

Il ne reste donc que :
- les données mod 7 de g et g′, à savoir (a, b, c, d) et (a′, b′, c′, d′) ;
- la matrice ρ̄(h) des jumelles, qui est concrète : ((6, 0, 6), (6, 1, 0), (1, 1, 3), (0, 0, 2)) dans 𝔽₇[x]/x³.

## 3. Ce qui est démontré en Lean (`L7Mod7.lean`)

1. **L'anneau R₇ = 𝔽₇[x]/x³.** C'est une structure à trois coefficients `ZMod 7`, munie d'une instance `CommRing` (axiomes démontrés par `ext` et `ring`). Le morphisme π₇ : ℤ[u^±] → R₇ envoie u sur 1 + x.
   - `c0_pi7` : le coefficient constant de π₇(p) est p(1) mod 7.
   - `pi7_sq` : le coefficient de x² de π₇((u − 1)²Q) est Q(1) mod 7.
2. **`first_order`** : pour **tout** mot w, ρ̄(w)·P − P·m(w) ≡ 0 (mod x²), avec P = 1 + xJ.
   - La preuve est une récurrence sur les mots : deux cas de base vérifiés par `decide`, un cas inverse et un cas produit traités algébriquement.
   - Il n'y a **aucune table**.
   - On en déduit `col` : ρ̄(w)e₁ = (a + (b+c)x + (d−a)x², c + (d−a)x − (b+c)x²) + O(x²)-termes.
3. **ρ̄(h) des jumelles.**
   - `L0` est un mot explicite de 51 lettres pour EW.
   - `evZ_L0` et `ev7_L0` sont démontrés par `decide +kernel`.
   - `rep_h` donne ρ̄(h) pour **tout** mot h tel que m(h)W = E, via `rep_congr` de `Presentation.lean`.
4. **`pi7_DL`** et **`pert`** :
   - `pi7_DL` : π₇(D) = det(M̄ v̄, w̄) ;
   - `pert` : les termes en x² des colonnes n'agissent qu'à travers leur coefficient constant.
5. **`core7`** : noyau fini par `decide +kernel`. Il couvre les 1764 données mod 7 admissibles et compile en quelques secondes.
   - `core7_nonvacuous` vérifie que des cas existent, avec n = 1 et avec n = 2.
6. **Assemblage.**
   - `d2_mod7` : la seconde relation (E − 1)f′ = −786f′ − 28f est obtenue sur ℤ, en simplifiant par 28 avec `linear_combination`.
   - `d2_mod7_table`, `d2_ne_zero_of_mod7`, `level_mod7`, `lv_table` en découlent.

**Compilation** (`bash /tmp/lh/r.sh L7Mod7`) : **exit 0, 0 erreur, aucun `sorryAx`**, 4 avertissements de style (linter). Le fichier compile en ≈ 25 s. Tous les théorèmes dépendent seulement de [propext, Classical.choice, Quot.sound].

## 4. Limites

- L'énoncé est propre aux jumelles : E est concrète. Pour une autre classe, il suffirait de remplacer `L0`, `ev7_L0` et les deux conditions linéaires mod 7, puis de relancer `core7`. Une version pour toute classe avec 7 | m demanderait de traiter ρ̄(h) symboliquement ; ce n'est pas fait.
- On suppose, comme dans `E2Bridge`, que D = (u − 1)²Q. La double annulation est démontrée ailleurs dans le dépôt.
- Le lien n ≡ −zY avec la paramétrisation de B est **calculé**, et vérifié à la main ; il n'est pas en Lean.
- 240 | d₂ n'est pas traité.
- La non-annulation de d₂ quand n ≡ ±2 (mod 7) reste ouverte : la loi mod 7 n'exclut pas 0 dans ce cas.

## 5. Résumé (6 lignes)

1. (Calculé) ρ mod (7, x³) ne se factorise pas par SL₂(ℤ/49) : l'image de Γ(49) est 1 + x²sl₂(𝔽₇). Mais au premier ordre ρ ≡ (1+xJ)g(1−xJ) (cobord exact), et les termes en x² des colonnes ne comptent pas.
2. (Démontré en Lean) `first_order` : ρ̄(w)P ≡ P m(w) (mod x²) pour tout mot, sans table. `rep_h` calcule ρ̄(h) des jumelles.
3. (Démontré en Lean) `core7` : noyau fini, 1764 cas mod 7, `decide +kernel`.
4. (Démontré en Lean) **`d2_mod7`** : d₂·n ≡ 2 − 4n² (mod 7), avec n = det(f′, f). `d2_mod7_table` : d₂ ≡ 2n⁻¹ − 4n, n ≢ 0, et 7 | d₂ ⟺ n ≡ ±2.
5. (Démontré en Lean) **`d2_ne_zero_of_mod7`** : n ≢ ±2 (mod 7) ⇒ d₂ ≠ 0. `level_mod7` : k = d₂/240 ≡ n⁻¹ − 2n, ce qui redonne la table de LV (`lv_table`) et la loi B3 (t = −n).
6. Compilation de `L7Mod7.lean` : exit 0, 0 erreur, aucun `sorryAx`, aucun `native_decide`, axiomes standard seulement.
