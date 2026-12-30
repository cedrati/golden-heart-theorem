# Piste MF : d₂ est-il de type Eisenstein ou fait-il intervenir des formes paraboliques de poids 4 ?

Agent MF, 30/12/2026. Rien n'est commité. Scripts dans ce dossier ; ils importent `../W/wlib.py` et `../C/lib.py`.
Étiquettes : **démontré (preuve écrite)**, **calculé** (exact, en `Fraction`, dans les bornes dites), **conjecture**.
Jumelles (1,9,11,2,2), E = (−575, −232; −518, −209), m = 28, A = E − I, R = A/m.

## 0. Réponse courte

**Purement Eisenstein. Aucune forme parabolique n'intervient.** d₂ est la « primitive » d'un 1-cocycle C̃ du groupe Γ′ = SL₂(ℤ) ∩ R⁻¹SL₂(ℤ)R ≅ Γ⁰(196), à valeurs dans V₂ (les formes quadratiques binaires). La classe de C̃ est non nulle. Elle est propre pour T_p avec la valeur propre 1 + p³, et sa composante parabolique est nulle. Les newforms de poids 4 de niveau 7, 14, 28, 49, 98 et 196 ne jouent donc aucun rôle. Et cette classe est **la même** pour les jumelles, le témoin fertile et le cousin fertile : elle ne sépare pas les classes.

## 1. Le groupe et le cocycle (tâche 1)

**Notations.** P est le cocycle d'Eisenstein de SL₂(ℤ) à valeurs dans V₂, pour l'action (Q|h)(v) = Q(hv) :
- P_{gh} = P_g|h + P_h, avec P_S = 0 et P_T = x² + xy − y²/2 ;
- c'est le Q_{Z(g)} de l'agent W, et φ(g) = P_g(e₁) ;
- contrôle (calculé) : cocycle et φ vérifiés, 0 échec sur 1000 tests (`t1_cocycle.py`).

**MF1 (démontré).** Le groupe est Γ′ := {γ ∈ SL₂(ℤ) : RγR⁻¹ ∈ SL₂(ℤ)} = V⁻¹Γ⁰(196)V, avec V = (−317, −127; 5, 2), la matrice de Smith de B.
- *Preuve.* R = U·diag(1/14, 14)·V. Pour δ = VγV⁻¹ = (a, b; c, d), on a DδD⁻¹ = (a, b/196; 196c, d). Il est entier ⟺ 196 | b.
- Indice 336, 24 pointes (calculé, `t2_hecke.py`).
- Γ⁰(14) ne suffit pas : hors de Γ⁰(196), l'admissibilité n'est conservée que dans 84 cas sur 190 (calculé).

**MF2 (démontré ; calculé 300/300).** Pour γ ∈ Γ′ et f admissible :

  **d₂(γf) − d₂(f) = C̃_γ(f), avec C̃ := 28·(P^R − P) + δq**,

où :
- P^R_γ := P_{RγR⁻¹}|R est le cocycle conjugué ;
- q(v) = det(Y(h)Ev, Rv) + 2·det(v, Rv) est la forme quadratique de W ;
- δq_γ = q|γ − q.

*Preuve.* On part de la forme de W, d₂ = m·t + m·[φ(g′) − φ(g)] + q(f), avec Rg = g′T^t. On remplace g par γg et g′ par γ′g′, où γ′ = RγR⁻¹. Alors t ne change pas, et φ(γg) = P_γ(f) + φ(g). ∎

Ici d₂ est la forme de W, paire en f, et vaut ±d₂. On a vérifié que c'est la formule de W : 400/400 (calculé).

## 2. Décomposition d'Eichler–Shimura (tâche 2)

**Dimensions (calculé, PARI `mfdim`, `t3_dims.txt`).**

| N | 1 | 2 | 4 | 7 | 14 | 28 | 49 | 98 | 196 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dim S₄(Γ₀(N)) | 0 | 0 | 0 | 1 | 4 | 9 | 10 | 34 | 72 |
| dim S₄^new(Γ₀(N)) | 0 | 0 | 0 | 1 | 2 | 2 | 8 | 10 | 10 |
| dim E₄ = nombre de pointes | 1 | 2 | 3 | 2 | 4 | 6 | 8 | 16 | 24 |

- Les newforms rationnelles 7.4.a.a, 14.4.a.a, 14.4.a.b, 28.4.a.a et 28.4.a.b ont été identifiées : les a_p de PARI ont été comparés aux pages LMFDB consultées.
- S₄(SL₂(ℤ)) = 0, donc dim H¹(SL₂(ℤ), V₂) = 1 : c'est confirmé.
- dim H¹(Γ′, V₂) = 2·72 + 24 = 168.

**MF3 (démontré, avec des résultats classiques cités : Eichler–Shimura, la décomposition H¹ = H¹_par ⊕ H¹_Eis stable par Hecke, et la borne de Deligne).** [C̃] ≠ 0 et sa composante parabolique est nulle.

*Preuve.*
1. Comme H¹(SL₂(ℤ), V₂) est de dimension 1, [P] est propre pour T_p, de valeur propre σ₃(p) = 1 + p³ (celle de E₄).
2. Pour p ∤ 196, la restriction à Γ′ et la conjugaison par R commutent avec T_p. Donc [P|_Γ′], [P^R] et [C̃] sont dans l'espace propre de valeur propre 1 + p³.
3. Sur H¹_par ≅ S₄ ⊕ S̄₄, les valeurs propres sont des a_p avec |a_p| ≤ 2p^{3/2} < 1 + p³. La projection parabolique de [C̃] est donc nulle. ∎

**Vérification exacte (calculé, `t2_hecke.txt`).**
- On calcule T_p sur les 114 générateurs de Schreier de Γ′, puis on résout T_pC̃ − λC̃ = δQ, d'inconnues λ et Q. Le système a une solution unique : λ = 28, 126 et 1332 pour p = 3, 5 et 11, c'est-à-dire λ = 1 + p³.
- Il en va de même pour P|_Γ′ et pour P^R. Au niveau 1, T_p[P] = (1 + p³)[P] pour p = 2, …, 13.
- C̃, P|_Γ′, P^R et P^R − P ne sont pas des cobords.
- Le test pour p = 3 exclut aussi toute composante d'Eisenstein à caractère χ non trivial mod 7. En effet, χ(3) + χ̄(3)·27 = 28 force χ(3) = 1, et 3 engendre (ℤ/7)^×.

Le cocycle vit donc dans le plan engendré par E₄(τ) et son conjugué de niveau 196 (E₄(196τ), après conjugaison), à caractère trivial.

**Vecteur de bord (calculé ; nullité aux pointes admissibles démontrée).** En chaque pointe s = g∞, avec P_s = gT^{w}g⁻¹, l'invariant C̃_{P_s}(ge₁) vaut 28·(λ_s²·w′_s − w_s).
- Il est **nul exactement aux 6 pointes admissibles**, toutes de largeur 1.
  - *Preuve de la nullité.* Si f = ge₁ est admissible, Rg = g′T^t, donc R(gT^kg⁻¹)R⁻¹ = g′T^kg′⁻¹ : la largeur vaut 1 et λ = 1.
- Il est non nul aux 18 autres pointes : valeurs −38415/7, 67200, 1075620, 420, −105, …
- Lecture : la série d'Eisenstein F associée à [C̃] a un terme constant nul exactement aux pointes admissibles. C'est une **interprétation** : le dictionnaire bord ↔ largeur × terme constant est classique, mais sa normalisation n'a pas été refaite ici.

## 3. Conséquences (tâche 3)

- **Classes de pointes (démontré + calculé, `t4_cuspclass.txt`).** Les points admissibles forment 6 orbites de Γ′, indexées par t = zY mod 7 ∈ (ℤ/7)^×.
  - t est invariant : pour δ ∈ Γ⁰(196), z′Y′ ≡ ad·zY ≡ zY (mod 7).
  - E envoie t sur −t.
  - La loi de B, d₂/240 ≡ 2t − t⁻¹, se lit classe par classe. **Un zéro ne peut se trouver que dans les deux classes t = ±2, échangées par E.** Il reste donc une seule orbite, celle de f₁ = (−5, 17), où d₂ = ±1680.
  - Reformulation (démontré, d'après MF2) : **les jumelles sont stériles ⟺ C̃_γ(f₁) ≠ −d₂(f₁) pour tout γ ∈ Γ′**, c'est-à-dire qu'une valeur rationnelle explicite d'un cocycle d'Eisenstein n'est jamais atteinte.
- **Universalité (calculé, `t5_universal.txt`, 6 classes de m = 28, toutes de type de Smith (2, 392)).** Pour les jumelles, leur miroir, le cousin (2,2,5,5,5), le témoin (1,1,1,2,1,2,1,2,6), (1,4,8,3,5) et (1,5,3,8,4) :

  **d₂ = 28·[Ψ(z, 14Y) − Ψ(14z, Y)] + Q_cl(z, Y)**,

  avec Q_cl une forme quadratique binaire entière propre à la classe. Elle dépend du choix de V : pour les jumelles, avec le V de B, on retrouve −10·(30786, 123355, 165186). Le test donne 0 échec sur 104 à 115 points par classe.
  - Le vecteur de bord de [C̃] est **identique** pour les jumelles, le témoin et le cousin (calculé).
  - Dans les classes fertiles, les zéros existent : par exemple −5/26 pour le cousin, −2/11 et −46/99 pour le témoin.
  - **Les zéros des classes fertiles ne sont donc pas des compensations entre une partie d'Eisenstein et une partie parabolique** : il n'y a pas de partie parabolique. L'information propre à la classe est entièrement dans Q_cl (et dans les constantes d₂(f_s)), pas dans la classe de cohomologie.
- **Littérature (vérifiée en ligne).** Les cadres existants ne s'appliquent pas tels quels :
  - [Stucker–Vennos–Young, arXiv:1907.01524](https://arxiv.org/abs/1907.01524) et [Tranbarger, arXiv:2512.17139](https://arxiv.org/abs/2512.17139) traitent des séries d'Eisenstein attachées à des paires de caractères **primitifs non triviaux**. Notre classe est à caractère trivial (oldforms de niveau 1), donc hors de leur cadre ;
  - [Nguyen–Ramirez–Young, arXiv:2008.06077](https://arxiv.org/abs/2008.06077) étudient le **noyau** des sommes de Dedekind newform, en poids 2. Notre question est un ensemble de niveau affine en poids 4, une question analogue mais différente ;
  - [Murakami, arXiv:2602.16159](https://arxiv.org/abs/2602.16159) construit des sommes de Dedekind généralisées pour des formes modulaires générales, comme limites radiales d'intégrales d'Eichler. C'est une piste possible pour écrire C̃_γ(f₁) comme limite radiale de l'intégrale d'Eichler de F, qui converge aux pointes admissibles puisque F y est parabolique. **Non fait.**

## 4. Ce qui est gagné, honnêtement (tâche 4)

**Gagné :**
- la question est tranchée : il n'y a pas de formes paraboliques, donc pas de valeurs L de newforms, et la piste « compensation Eisenstein/parabolique » est fermée ;
- le bon groupe est Γ′ ≅ Γ⁰(196), et les 6 orbites admissibles sont étiquetées par zY mod 7 ;
- la réduction à une seule orbite (t = ±2) et à une équation de cocycle ;
- la forme universelle « fonction de Hecke commune + forme quadratique de classe ».

**Négatif :**
- l'aspect Eisenstein ne donne **aucune** minoration ;
- la classe de cohomologie est la même pour les classes fertiles et stériles de m = 28 ;
- la non-annulation de d₂ reste une **conjecture**.

**Non démontré en général :** la forme universelle pour les 5 classes autres que les jumelles. Elle est seulement calculée (le calcul symbolique de B n'a été fait que pour les jumelles).

## 5. Fichiers

| Fichier | Rôle |
| --- | --- |
| `mflib.py` | P, action, d₂ (forme de W), Γ′, C̃ |
| `t1_cocycle.py` / `.txt` | cocycle, accord avec W, MF2 |
| `t2_hecke.py` / `t2_hecke*.txt` | indice, générateurs, pointes, bord, test de Hecke ; jumelles, témoin, cousin |
| `t3_dims.py` / `.txt` | dimensions de S₄ et newforms (PARI) |
| `t4_cuspclass.py` / `.txt` | classes t = zY mod 7, action de E |
| `t5_universal.py` / `.txt` | forme universelle pour 6 classes de m = 28 |
