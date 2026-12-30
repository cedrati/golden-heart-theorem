# Piste PU : neutralité des blocs (familles de pompage de LV)

Agent PU, 30/12/2026. Rien n'est commité, aucun fichier existant n'a été modifié. Tout est dans `PU/`.
Notations : m = 28, t = −786, (n, Y) comme chez S2/CP, γ = (Y b; n d) ∈ SL₂(ℤ), T^x = (1 x; 0 1), J = diag(1, −1). F, F₁ et γ₂ sont ceux de P.

## 1. Reformulation matricielle (démontré, preuve écrite ; calculé)

**(a) Matrice de la paire.** Posons r := (m(Y + d + m) + 2)/n et U := (m r; 0 m) = m·T^{r/m}.
- r est entier ⟺ n | R = mY² − tY + m.
- On a **r ≡ 2n⁻¹ (mod m)**.
- La matrice E_{n,Y} de CP (Prop. 4) vérifie **X γ = γ + U**, soit **X = I + Uγ⁻¹**.
- *Preuve.* On a (X − I)γe₀ = me₀, et det(X − I) = 1 − tr X + det X = m². Donc (X − I)γ = (m r′; 0 m), et la condition de trace fixe r′ = r.

**(b) Formule de d₂ sans quotient.** On pose γ_a := (γ + U)J ; sa première colonne est (Y + m, n). La loi F₁ de P, appliquée aux deux termes de la formule de K, donne :

  **d₂ = F₁(γ) − F₁(γ_a) + r − 2n.**

- Les termes quadratiques (a² + d²)/(2n) se simplifient exactement.
- Vérifié sur 3 000 couples de chacune des 5 classes, avec des représentants γT^k : 0 échec (`t4_formula.py`).

**(c) Action de conjugaison.** Les couples admissibles (n, Y) correspondent, via n = −X₁₀/m et Y = (X₁₁ − 1)/m, aux conjugués X = P⁻¹EP (P ∈ SL₂ℤ) tels que X₁₀ ≡ 0 et X₁₁ ≡ 1 (mod m).
- Γ₀(m) agit par X ↦ GXG⁻¹, en préservant l'admissibilité **et la classe**.
- C'est une conséquence directe de CP Prop. 4 ; vérifié sans exception (`t2_general.py`, `t11_classes.py`).

## 2. Les familles de LV sont des pompes bilatérales (démontré en Lean pour la famille 34 ; démontré, preuve écrite, en général)

**Définition.** On se donne G₁ ∈ SL₂ℤ hyperbolique avec G₂ := T^{−s}G₁⁻¹T^{s} ∈ SL₂ℤ, où s = r/m. Autrement dit, **G₁UG₂ = U** : les deux blocs insérés sont conjugués, de façon rationnelle, par le translaté T^s. La pompe est γ_j = G₁^j γ G₂^j.

**Lemme de pompe (démontré en Lean, `PUBlocks.lean`).**
- Pour tout j : G₁^j U G₂^j = U, et γ_j + U = G₁^j(γ + U)G₂^j.
- Si X γ = γ + U, alors X_j := G₁^j X G₁^{−j} vérifie **X_j γ_j = γ_j + U**.
- **Conséquence (démontré, preuve écrite).** r est constant, (n_j, Y_j) est admissible, X_j est conjugué à X, donc **la classe est préservée pour tout j**.

**Familles des jumelles (calculé).**
- Pour les 3 familles de LV (niveaux 34, 7, −841), on a G₁ = M_H M_V M_H⁻¹ (H est la tête) et G₂ = (M_T D)⁻¹ M_W (M_T D) (T est la queue). Le mot d'indice j a pour matrice G₁^j γ₀ G₂^j.
- Exemple, niveau 34 : G₁ = (473 −309; 672 −439), G₂ = (−199 69; −672 233), U = (28 10; 0 28).
- **En Lean**, pour la famille 34 et pour tout j ∈ ℕ (sans sorry, axiomes standard, exit 0) : `word_eq` (mot_j = G₁^jγ₀G₂^j), `family34_admissible`, `family34_det` (−1) et `family34_trace` (−784).

**Autres paires (calculé, `t13_famall.py`).** Parmi les paires « deux blocs insérés, même niveau » trouvées à la façon de `famfind` de LV, la plupart sont exactement des conjugaisons par G₁ = M_H M_X M_H⁻¹ :

| Classe | Conjugaisons exactes | Paires testées |
| --- | --- | --- |
| jumelles | 250 | 270 |
| (2,2,5,5,5) | 66 | 88 |
| (1,4,8,3,5) | 27 | 43 |
| (1,1,1,2,1,2,1,2,6) | 50 | 144 |

Le reste, souvent avec det G₁ = −1, relève d'un autre mécanisme et n'a pas été analysé.

## 3. Neutralité pour tout j

**Théorème C (démontré, preuve écrite).** Pour toute pompe bilatérale de valeur propre λ (λ + λ⁻¹ = tr G₁) et tant que n_j > 0 :

  **d₂(j) = β + αj + pλ^{2j} + p′λ^{−2j}**,  avec **α = 2m·c(G₁)·(tr γ₂(G₂) − tr γ₂(G₁)) / (tr(G₁)² − 4)**.

*Preuve.*
- Les entrées de γ_j, de γ_{a,j} = G₁^jγ_a(JG₂J)^j et n_j sont dans ⟨λ^{2j}, 1, λ^{−2j}⟩.
- γ₂(G^j) = Σ G^iγ₂(G)G^{j−1−i}. Sa partie en j vaut jℓ(G)G^jΣ_G, avec Σ_G = Π₊ − Π₋ et ℓ(G) = tr γ₂(G)/(λ − λ⁻¹). Ici tr(G⁻¹γ₂(G)) = 0, car det ρ̃ = 1.
- On a γ₂(JgJ) = Jγ₂(g)J (même cocycle sur S et T), donc ℓ(JG₂J) = ℓ(G₂). On a aussi Σ_{G₂} = −T^{−s}Σ_{G₁}T^s et G₁^jT^sG₂^j = T^s.
- Les termes en jλ^{±2j} se compensent alors entre γ et γ_a. Il ne reste que −jm(ℓ(G₁) − ℓ(G₂))(Σ_{G₁})₁₀.
- tr γ₂ est une fonction de classe sur GL₂ℤ (coefficient en x² de tr ρ) ; c'est vérifié sur 500 conjugués.

**Corollaire (démontré, avec un calcul fini).** La pompe est neutre pour tout j ⟺ d₂(0) = d₂(1) = d₂(2) = d₂(3), car la suite satisfait une récurrence d'ordre 4.
- **Les trois familles des jumelles sont neutres pour tout j ≥ 0** (calcul exact j ≤ 30, n jusqu'à ~10¹⁰⁰, `t15_proof.py`).
- Pour ces familles, α = 0 se lit directement : G₁ et G₂ sont conjugués au même bloc, et tr γ₂(M(1,1,10,1)) = 825.
- La formule de α est vérifiée sur 714 pompes (`t10_alpha.py`).

**Calculé (`t7_crit.py`, `t9_coef.py`, `t11_classes.py`).** On a scanné toutes les insertions G₁ = M_H M_V M_H⁻¹ (V une rotation du bloc de la classe) qui donnent une pompe bilatérale :
- jumelles : 1 923 neutres et 616 non neutres ;
- **critère à un pas** : d₂(1) = d₂(0) ⟺ neutre (jusqu'à j ≤ 7), 0 exception sur 2 539 ;
- toute double insertion propre (le mot obtenu est u avec V et V′ insérés) est neutre : 1 242 sur 1 242 ;
- trichotomie observée : soit α = p = p′ = 0, soit p ≠ 0. Jamais α ≠ 0 avec p = 0 ;
- tr γ₂(G₁) ≠ tr γ₂(G₂) ⇒ non neutre (α ≠ 0) ;
- autres classes : familles neutres vérifiées pour j ≤ 30 dans (1,4,8,3,5) [(3,1,1,8)] et (1,1,1,2,1,2,1,2,6) [(7,1,2,1)], 20 chacune. Pour (2,2,5,5,5), les blocs (13,4,1) et (4,1,1) ont des traces différentes et ne forment pas une pompe de ce type (0 neutre).
- **Conjecture PU1** : une pompe bilatérale est neutre ⟺ d₂(1) = d₂(0). Il resterait à montrer que p = 0 entraîne α = 0.

## 4. Étape (ii) de LV : réduction à des cœurs (calculé, résultat négatif)

**Procédure (`t14_cores.py`).** On réduit chaque couple des jumelles (fichier complet `small`, |d₂| < 480 000, n ≤ 10¹¹, 6 078 couples) en retirant itérativement des pompes neutres : on prend X ↦ G₁⁻¹XG₁ avec n qui décroît.
- Avec les blocs de LV, puis, en variante (`ANY=1`), avec tout sous-mot de longueur paire ≤ 10.

**Résultats.**
- **5 264 cœurs pour 6 078 couples** (profondeur ≤ 2) : la réduction ne retire que ~13 %.
- Les cœurs d'un niveau fixé ne sont pas en nombre fini. Le niveau 7 a 36 cœurs, dont n = 149, 821, …, 1,4·10⁸.
- Le nombre de cœurs croît avec n : 9, 36, 146, 232, 258, 451, 878, 1 221, 2 033 par décade de 10² à 10¹⁰.
- **min |k| sur les cœurs vaut 7 dans chaque décade de 10⁵ à 10¹⁰** : |d₂| ne croît pas avec la taille du cœur.
- Le nombre de couples de niveau ±7 par décade (2, 6, 2, 6, 24, 11, 31) croît plus vite qu'une réunion finie de familles géométriques (chacune donne ~1 terme par 3 décades).

**Conclusion.** Avec ces pompes, l'étape (ii)–(iii) de LV est **fausse telle quelle**. Les familles de pompage n'expliquent qu'une petite partie des répétitions de niveau. D'autres mécanismes (conjugaisons G ∈ Γ₀(28) non issues d'une insertion de bloc, réécritures locales) seraient nécessaires ; ils ne sont pas trouvés ici.

## Fichiers

`pulib.py`, `pumpcore.py`, `explore.py`, `ex2.py`, `ex3.py`, `t1_conj.py` … `t15_proof.py`, `PUBlocks.lean` (compilé dans /tmp/lh : exit 0, 0 erreur, 0 sorry, axiomes propext/choice/Quot.sound).

## Résumé (8 lignes)

1. (Démontré) Un couple admissible correspond à γ ∈ SL₂ℤ et U = (28 r; 0 28), avec r ≡ 2n⁻¹ (mod 28). On a X = I + Uγ⁻¹ et **d₂ = F₁(γ) − F₁((γ + U)J) + r − 2n**.
2. (Démontré en Lean) Les familles de LV sont des pompes bilatérales γ ↦ G₁γG₂ avec G₁UG₂ = U (blocs conjugués par T^{r/28}). Pour tout j, X_j = G₁^jXG₁^{−j}, donc admissibilité et classe sont préservées (famille 34 formalisée pour tout j).
3. (Démontré) Pour toute pompe bilatérale, d₂(j) = β + αj + pλ^{2j} + p′λ^{−2j}, avec α = 2m·c(G₁)(tr γ₂G₂ − tr γ₂G₁)/(tr²G₁ − 4).
4. (Démontré + calcul fini) La neutralité pour tout j équivaut à 4 valeurs égales. Les familles de niveaux 34, 7 et −841 sont neutres pour tout j (calcul exact jusqu'à j = 30).
5. (Calculé) Sur 2 539 insertions : neutre ⟺ d₂(1) = d₂(0), et toute double insertion propre est neutre. La neutralité exige tr γ₂(G₁) = tr γ₂(G₂) et p = 0. La conjecture PU1 est « un pas suffit ».
6. (Calculé) Il y a des familles neutres de même nature dans (1,4,8,3,5) et (1,1,1,2,1,2,1,2,6). Les blocs (13,4,1)/(4,1,1) de (2,2,5,5,5) ne forment pas une pompe bilatérale.
7. (Calculé, négatif) La réduction aux cœurs laisse 5 264 cœurs sur 6 078 couples. Le niveau 7 a des cœurs à toutes les échelles (jusqu'à 10⁸), et min |k| sur les cœurs reste 7 jusqu'à n ~ 10¹⁰.
8. (Conclusion) La neutralité des blocs est établie, mais la stratégie de descente de LV (cœurs finis, |d₂| croissant) échoue avec ces pompes. 0 ∉ L reste ouvert.
