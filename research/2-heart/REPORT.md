# Note 58 — Le cœur F3, ses flancs compatibles, et la matrice Λ

> **Archive, 28 décembre 2026.** Rapport de travail d'un agent Claude. Les fichiers Lean `Coeur.lean` et `Coeur2.lean` s'appellent ici [`Heart.lean`](../../lean/Heart.lean) et [`HeartExtras.lean`](../../lean/HeartExtras.lean).
> - La surjectivité de la famille dorée, annoncée ci-dessous « sur papier », est maintenant vérifiée par Lean : [`GoldenAll.lean`](../../lean/GoldenAll.lean).
> - Le total « 605 » ci-dessous ne compte que les cas où s ≡ ±1 modulo p. Sans ce filtre, il y a 741 coïncidences ; les 136 de plus viennent de quatre autres cœurs ([`6-the-136`](../6-the-136/)).
> - Les « 60 » classes sans famille ci-dessous venaient d'une recherche trop courte : elles ont toutes une famille ([`5-last-sixty`](../5-last-sixty/results.txt), [`7-every-class`](../7-every-class/results.txt)).
> - Les chemins `/home/claude/…` désignent l'environnement de travail.

Labels : **PROUVÉ** (preuve écrite), **LEAN** (vérifié : code de sortie 0, `#print axioms` = propext,
Classical.choice, Quot.sound), **CALCULÉ** (calcul exact, ou modulo 2⁶¹−1 en deux points aléatoires), **CONJECTURÉ**.
Dossier : `/home/claude/note58_coeur/` (scripts `*.py`, Lean dans `lean/`). Rédigé en plusieurs passes ; voir §7.

## 0. Conventions

* ρ(S) = (0,−1;1,0), ρ(T) = (u,1;0,u⁻¹), δ = u−u⁻¹, w₋ = (1,−δ)ᵀ, N₆ = δ²+1, [n] = (uⁿ−u⁻ⁿ)/δ, X = uᵖ.
* L = S T⁻¹ S⁻¹ (matrice entière (1,0;1,1)), ρ(Lⁿ) = (uⁿ,0;[n],u⁻ⁿ).
* `~` : l'automorphisme T ↦ L, S ↦ S⁻¹ des mots (g~ = W g W, W = (0,1;1,0)). K₀ = (δ,1;1,−δ).
* J(γ) = 2ᵉ coordonnée de ρ(γ)w₋ (= tr ρ(γT) − u tr ρ(γ)), Σ(γ) = coin inférieur gauche de ρ(γ).
* « Coïncidence » = J(γ_a) = u⁻¹Σ(γ_b), γ_a, γ_b normalisés (0 < a*, b* < s), b = a − m (ou miroir s−a, s−b).
  Les fractions continues des classes sont celles de cover.py/core.py.
* Mots du cœur (p ∈ ℤ quelconque dans les identités ; p ≥ 3 dans les comptages), g, g' mots quelconques :
  `A(g,g') = g'⁻¹ S⁻¹ · L^{p−1}T · g~ · S T`,  `B(g,g') = g'⁻¹ S⁻¹ · T^{p+1} · g`.
  Le bloc (L^{p−1}T, T^{p+1}) est le cœur [x+p−1,1,x] ↔ [x,x+p+1], x étant absorbé dans les flancs.

## 1. La matrice Λ et le critère exact (tâche 1)

τ = (N₆X − X⁻¹)/δ, τ̄ = (X − N₆X⁻¹)/δ, et  **Λ = ( uτ̄ , [p−2] ; 0 , u⁻¹τ )**.

* **Identité du cœur (LEAN `core_matrix`)** : ρ(S)⁻¹(ρ(L^{p−1}T)K₀ − ρ(T^{p+1})) = Λ.
* **Torsion (LEAN `til_K0`)** : ρ(g~)K₀ = K₀ρ(g) pour tout mot g ; et ρ(ST)w₋ = u⁻¹K₀e₁ (`ST_w`).
* **Identité d'assemblage (PROUVÉ ; LEAN via `assemble`)** : pour TOUS mots g, g',
  ρ(A(g,g'))w₋ − u⁻¹ρ(B(g,g'))e₁ = u⁻¹ ρ(g')⁻¹ Λ ρ(g) e₁.
  Donc J(A) = u⁻¹Σ(B) **ssi** Λv_x ∥ v_{x'}, où v_x = ρ(g)e₁ (vecteur de pointe de x = g·∞, défini à unité près)
  et x' = g'·∞ ; le défaut (ligne du haut) est u⁻¹c si Λρ(g)e₁ = cρ(g')e₁.
* En u = 1, Λ = (p, p−2; 0, p) : translation **non entière** z ↦ z + (p−2)/p ; d'où nécessairement x' = x + (p−2)/p
  (PROUVÉ). C'est la règle « l₁ = r + (p−2)M » (rule.py du coordinateur), lue dans la convention N = pM des flancs.
* **Entrelacement (LEAN `Lam_T`, `Lam_P`, `inter_inv`)** : Λρ(T) = ρ(T)Λ et Λρ(P) = ρ(P')Λ exactement, avec
  P = LᵖTL⁻ᵖ (parabolique en 1/p) et P' = (TL⁻ᵖ)T(TL⁻ᵖ)⁻¹ (en (p−1)/p). Points de base (LEAN) : Λe₁ = uτ̄·e₁ (x = ∞),
  Λv_{1/p} = −τ·v_{(p−1)/p}.
* **Ensemble admissible** A_p = {x : Λv_x ∥ v_{x+(p−2)/p}} :
  H·∞ ∪ H·(1/p) ⊂ A_p, H = ⟨T,P⟩ : **LEAN** (`Adm`, `adm_lam`).
  Égalité : **CALCULÉ** pour tout dénominateur N ≤ 3000, p = 3..12 (Aset.py, orb2.py ; p=3 : 8427 points, p=4 : 1695,
  p=5 : 675, …). Inclusion inverse : **CONJECTURÉ** (pas de preuve de descente).
* Équivalence avec la règle « M/e ∈ ⟨S,T^p⟩·∞ » : z ↦ pz−1 envoie T ↦ T^p, P ↦ L^{−p}, et ⟨T^p,L^p⟩ est d'indice 2
  dans ⟨S,T^p⟩ (S échange les générateurs), les deux orbites (types ∞ et 1/p) se réunissant en ⟨S,T^p⟩·∞
  (PROUVÉ, argument du coordinateur relu). Identification r/N = g·∞, l₁/N = g'·∞ dans les conventions de flank.py :
  **CALCULÉ** (0 désaccord, ci-dessous).
* **Contrôle flank.py (CALCULÉ, verif.py)**, prédiction « r/N ∈ A_p et l₁ = r+(p−2)N/p » contre l'exactitude :
  p=3 : 3790 candidats, 268 exacts, **0 désaccord** ; p=4 : 2414/60, 0 ; p=5 : 1598/52, 0.
* **Défaut (PROUVÉ, LEAN `defect_J`)** : type ∞ : λ = τ̄ = J(Lᵖ) ; type 1/p : λ = −u⁻¹τ = u⁻¹J(L⁻ᵖ).
  δτ = u^{p+1}−u^{p−1}+u^{p−3}−u^{−p−1} (Jones de T(2,p) à unité/miroir près, cf. F3_laurent). Il ne dépend que
  du type, parce que les entrelacements sont exacts (sans scalaire).
* Forme intrinsèque (note 59, relue) : Λ commute à ρ(T), donc est diagonale dans la base propre (e₁, w₋) de ρ(T)
  (ρ(T)w₋ = u⁻¹w₋), de valeurs propres uτ̄ et u⁻¹τ (PROUVÉ). Le critère général « un entrelaceur T→T, P_c→P_{c'} existe
  ssi JJ̄(c) = JJ̄(c') » (Prop. 1 : tr ρ(TP_c) = 2 − J(c)J̄(c), relue et contrôlée, Lean du coordinateur Critere.lean)
  s'applique ici avec c = 1/p, c' = (p−1)/p.

## 2. Théorème « cœur + flancs compatibles » et comptages (tâche 2)

**Théorème (LEAN `Coeur.core_laurent`, `core_any`).** Pour tout p ∈ ℤ et toute paire admissible (g,g') — engendrée par
(1,1) [type ∞] et (Lᵖ, TL⁻ᵖ) [type 1/p] sous (g,g') ↦ (T^{±1}g, T^{±1}g'), (P^{±1}g, P'^{±1}g'), (gTⁿ, g'Tⁿ) —
J(A(g,g')) = u⁻¹Σ(B(g,g')) dans ℤ[u,u⁻¹], défaut τ̄ ou −u⁻¹τ ; idem pour tous mots de mêmes matrices entières.

**Classe de conjugaison (CALCULÉ, cls.py)** : E = (γ_bT⁻¹S⁻¹)⁻¹γ_aW (dét −1, trace −m²). Les 1207 triplets :
m = p et E ~ mot cyclique (1,p−1,p−1) (défaut T(2,p)) : 1029 ; m=3, (9) : 20 ; m=4, (1,1,7) : 16 ; m=6, (3,3,3) : 142.
Pour A(g,g'), B(g,g') : E = (STg⁻¹) E_p (STg⁻¹)⁻¹ (PROUVÉ, calcul direct avec L = ST⁻¹S⁻¹).
Parmi toutes les classes de dét −1 et trace m², seule (1,m−1,m−1) a une trace quantique torique : CALCULÉ (m ≤ 24).

**Régénération indépendante (CALCULÉ, verif.py)** : arbre de H, construction entière, s < 30000 → exactement les 1029
hits toriques, 0 manquant, 0 en trop.

**Comptage (classes de cover.py ; s < 30000 : 605 classes)** :
* toriques : 516 ; F1–F9 en couvraient 260 (F3 202, F9 22, F4 19, F2 7, F6 5, F8 5) ;
* **des 345 restantes, 256 sont toriques donc expliquées** ; 89 non toriques : m=6 (3,3,3) 71, m=3 (9) 10, m=4 (1,1,7) 8.
* s < 3000 : 120 classes, 105 toriques ; après F1–F9 il en reste **38** avec les conventions de cover.py (et non 31 ;
  écart non résolu) : 23 toriques expliquées, 15 non toriques.
* Par les paires `Adm` elles-mêmes (cover_lean.py, mots A, B du fichier Lean, évaluateur neuf) : §5.

**F1–F9 comme instances (CALCULÉ, fw.py, p = 5,6,7)** : chaque famille = un point de l'arbre (mot signé
[p, j₁, −p, k₁, p, …]) : F1, F4 : [p] type ∞ ; F2 : [p,1,−p] ; F3 (k=2) : [p,3,−p] ; F5, F9 : [p,−1,−p] (type 1/p) ;
F6 : [p,−1,−p,1,p] ; F8 : [p,1,−p,1,p] (type ∞). Pas de dérivation Lean paramétrique de chaque famille.

**Famille dorée = p = 1 (LEAN `Lam_one`, `golden_core`)** : Λ = ρ(T⁻¹) exactement pour p = 1 ; donc toute paire
(g, T⁻¹g) est admissible et J(A(g,T⁻¹g)) = u⁻¹Σ(B(g,T⁻¹g)) pour tout mot g, défaut u⁻¹.
CALCULÉ (gold.py) : 972 couples obtenus, tous exacts, tous dorés (s | a²+a−1 ou miroir) ; 159/206 couples dorés s < 400
atteints par échantillonnage aléatoire (surjectivité CONJECTURÉE).

## 3. Autres cœurs (tâche 3)

**Cœur général (LEAN `core_vec_gen`)** : pour tous mots C_J, C_K, si ρ(S)⁻¹(ρ(C_J)K₀ − ρ(C_K)) = Λ_C et
Λ_Cρ(g)e₁ = cρ(g')e₁ alors ρ(g'⁻¹S⁻¹C_J g~ ST)w₋ = u⁻¹c e₁ + u⁻¹ρ(g'⁻¹S⁻¹C_K g)e₁.
Représentants minimaux des trois classes non toriques (gencore*.py, sympy exact) : Λ_C triangulaire supérieure,
commute à ρ(T) (critère PROUVÉ : (α,γ;0,β) commute à ρ(T) ⟺ α−β = δγ), et
* m=6 (3,3,3) : Λ_C(1) = (6,8;0,6), entrelace P_{1/3} → P_{5/3} ; défaut (u²+u⁻²)·(T(2,3) miroir) ; ensemble admissible
  = A₃ (N ≤ 900) ;
* m=3 (9) : Λ_C(1) = (3,2;0,3), entrelace P_x → P_{x+2/3} pour x = 7/15, 13/15, 41/90, 79/90, 253/555 ;
* m=4 (1,1,7) : Λ_C(1) = (4,2;0,4), entrelace P_x → P_{x+1/2} pour x = 13/20, 17/20, 51/80, 69/80, 217/340.
(Suite : théorème général « graine », §6.)

## 4. Lean (tâche 4)

`lean/` : Parity … Golden, F3 (copies inchangées) + **Coeur.lean**, **Coeur2.lean**, **Seed.lean** (§6) ; `build.sh`
(`lean -M 5500`, /tmp/ol retiré de LEAN_PATH) ; toute la chaîne exit 0 ; aucun `sorry`/`native_decide`.
Axiomes [propext, Classical.choice, Quot.sound] pour : til_K0, core_matrix, core_vec, Lam_P, adm_lam, core_laurent,
core_any, core_vec_gen, defect_inf, defect_cusp, Lam_one, golden_core, defect_J, seed_vec, seed_adm, seed_laurent,
seed_two, seed_six, two_laurent, six_laurent.
Non fait : F6/F8/F9 comme instances explicites ; graines m=3 (9) et m=4 (1,1,7) ; la congruence (coordinateur).
Note : census_inf.pkl provient d'un essai N ≤ 30 sans pas (obsolète) ; census_inf_out.txt vide (run N ≤ 8·pas tué par la limite) ;
les chiffres du recensement viennent de census_inf3_out.txt.

## 5. Vérification indépendante (tâche 5)

* verif.py (arbre de H + construction entière, sans Λ ni Lean) : 1029/1029 hits toriques (s < 30000), 0 en trop.
* cover_lean.py (mots A, B **tels qu'écrits dans Coeur.lean**, paires `Adm`, évaluateur modulaire neuf, indépendant de
  slope.py) : p=3 : 248/248 classes toriques, p=4 : 99/99, p=5 : 54/54, p=6 : 40/40, p=7 : 32/32 ; 0 paire non exacte,
  B toujours normalisé quand A l'est, rien hors des hits. p=8, 9 : interrompu par la limite de temps (couverts par verif.py).
* bfs_lean.py : 457 classes par BFS borné, mêmes contrôles, 0 anomalie.
* seedgen.py (graines de la note 59, test direct de l'admissibilité sur les pointes N ≤ 150) : les 89 classes non toriques
  des 345 sont régénérées : m=6 (3,3,3) 71/71, m=3 (9) 10/10, m=4 (1,1,7) 8/8 ; plus une classe dégénérée (5,2,1) hors cible.
* prop1.py : tr ρ(TP_c) = 2 − J(c)J̄(c) (Prop. 1 de la note 59) vérifiée exactement sur 6 pointes : correcte.

## 6. Graines (note 59) : théorème général et instances

**Théorème de la graine (LEAN `Seed.lean` : `seed_vec`, `seed_adm`, `seed_laurent`).** Mots g₁, g₂ ; X = ρ(g₁)K₀ − ρ(g₂).
Si X ρ(T) = ρ(T) X, si X ρ(w) = ρ(w') X pour chaque couple (w,w') d'une liste, et si Xρ(s₁)e₁ = cρ(s₂)e₁, alors pour toute
paire (g,g') engendrée (`AdmG` : base (s₁,s₂), T^{±1} à gauche, (w,w')^{±1} à gauche, Tⁿ à droite) :
J(g'⁻¹g₁ g~ ST) = u⁻¹ Σ(g'⁻¹g₂ g) dans ℤ[u,u⁻¹], défaut u⁻¹c. (Le cœur F3 est le cas g₁ = S⁻¹L^{p−1}T, g₂ = S⁻¹T^{p+1}.)

Instances LEAN :
* **graine scalaire m = 2** (`seed_two`, `two_laurent`) : g₁ = TS³T⁻¹ = (−1,2;−1,1), g₂ = ST⁻³ ; X = (u²+u⁻²)·I
  (Jones de l'entrelacs de Hopf T(2,2) à unité près) ; donc **toute** paire (g,g) : J(g⁻¹g₁g~ST) = u⁻¹Σ(g⁻¹g₂g) pour tout g.
  C'est la classe torique p = 2 (mot cyclique (1,1,1)) ; recensement : 1578 lignes m = ±2, toutes dans cette classe (CALCULÉ).
* **seconde branche m = 6** (`seed_six`, `six_laurent`) : g₁ = (4,7;−3,−5), g₂ = (1,2;−5,−9) ;
  **X = (u²+u⁻²)·Λ₃ exactement** (LEAN). Les paires admissibles sont donc exactement celles du cœur p = 3, et
  J(g'⁻¹g₁g~ST) = u⁻¹Σ(g'⁻¹g₂g) pour toute paire `Adm 3`. Défaut (u²+u⁻²)·(défaut p=3) : non torique mais produit de
  deux toriques. C'est la classe (3,3,3) : les 71 classes m=6 restantes (s < 30000) sont toutes produites (CALCULÉ, seedgen).
  Interprétation : graine m=6 = graine scalaire × graine p=3 (produit de défauts T(2,2)·T(2,3)).
* **famille dorée = cœur p = 1** (`Lam_one`, `golden_core`) : Λ₁ = ρ(T⁻¹). Classe E₁ = (−1,1;1,0) (mot (1)).
  Recensement : les 789 lignes dorées sont exactement les lignes m = 1 de la classe E₁ (CALCULÉ).
  **Surjectivité (PROUVÉ, sur papier)** : (i) pour toute paire de mots, E(A(g,g'),B(g,g')) = (STg⁻¹)E₁(STg⁻¹)⁻¹ ;
  (ii) réciproquement, si E(γ_a,γ_b) = hE₁h⁻¹ avec h ∈ SL₂(ℤ), alors g := h⁻¹ST, g' := (g₁g~STγ_a⁻¹)⁻¹ (entier) donnent
  γ_a = A(g,g'), γ_b = B(g,g') ; (iii) pour m = 1, E a trace −1 et dét −1, polynôme x²+x−1 de discriminant 5, nombre de
  classes 1, et E₁ (dét −1) est dans son propre centralisateur : toute telle E est SL₂(ℤ)-conjuguée à E₁ ;
  (iv) l'identité d'assemblage donne alors : (γ_a,γ_{a−1}) coïncidence ⟺ ρ(T⁻¹)v_g ∥ v_{g'} ⟺ g'·∞ = g·∞ − 1, condition
  **purement entière**. Comme toute paire dorée est une coïncidence (golden_T, Golden.lean), elle est de la forme
  (A(g,g'),B(g,g')) avec g' = ±T⁻¹gTᵏ : la famille p = 1 contient toutes les paires dorées (au décalage Tᵏ près, qui ne
  change le défaut que d'une unité). Non formalisé en Lean (Lemma A de Twisted.lean non utilisé).
  Corollaire (PROUVÉ) : pour m = 1, être une coïncidence est une condition entière (et golden_converse en est une forme).

**Recensement s < 3000 (census3.pkl : 6172 lignes, 767 clés de nœuds, 1007 classes E).**
Définition non vide de « expliqué » : la ligne appartient à une classe E dont la graine minimale (g = g' = 1) entrelace
EXACTEMENT au moins une parabolique P_c → P_{c'} (c pointe de dénominateur ≥ 1, c' = c + t/m), de sorte que la paire de
base a une orbite infinie de coïncidences sous ⟨T, P_c⟩ (théorème de la graine). Résultats (census_inf.py) :
* 1007 classes E ; 338 ont une graine qui entrelace exactement une parabolique de dénominateur N ≤ 3·(m/pgcd(m,t))
  (test exact modulo 2⁶¹−1 en deux points) : les 14 classes toriques et 324 classes non toriques ; 669 classes non
  toriques sans telle parabolique dans cette borne (la recherche N ≤ 8·pas a dépassé la limite de temps, non conclue).
* Lignes : 3640/3640 toriques et 1116/2532 non toriques sont dans une classe à famille infinie ; 1416 non toriques non (borne).
* Clés de nœuds (767) : les 518 clés à ligne torique ; **189 des 249 clés non toriques** ont une ligne dans une classe à
  famille infinie ; 60 n'en ont pas dans la borne de recherche.
  (Statut : CALCULÉ ; « famille infinie » découle alors du théorème de la graine LEAN, l'entrelacement étant vérifié
  numériquement et non formalisé classe par classe. Appartenir à une telle classe ne prouve pas que la ligne elle-même est
  dans l'orbite engendrée : pour les classes à ≥ 2 membres, voir ci-dessous.)
Classes à ≥ 2 membres (à miroir/inverse près ; 113 classes) : la classe est-elle engendrée depuis son membre minimal par
les paraboliques admissibles de dénominateur ≤ 250 (classgen.py) ? toriques : 6 entièrement, 8 partiellement ;
non toriques : 44 entièrement, 45 partiellement (borne N ≤ 250 insuffisante dans plusieurs cas : la classe (1,2,2), connue
entièrement engendrée, n'apparaît que partielle). 904 classes n'ont qu'un membre (à miroir près) pour s < 3000.
Anomalie : quelques coïncidences dégénérées (s = 5, 11, 19) produites par des graines non toriques tombent dans une autre
classe E que leur graine (artefact probable de normalisation/miroir pour s très petit) ; non résolu.

## 7. Liste finale des énoncés et statut

| Énoncé | Statut |
|---|---|
| Identité du cœur S⁻¹(ρ(L^{p−1}T)K₀ − ρ(T^{p+1})) = Λ, ρ(g~)K₀ = K₀ρ(g) | LEAN |
| Identité d'assemblage ρ(A)w₋ − u⁻¹ρ(B)e₁ = u⁻¹ρ(g')⁻¹Λρ(g)e₁ (∀ g,g') ; critère ⟺ Λv_x ∥ v_{x'} | PROUVÉ (LEAN pour ⇐) |
| Λ(1) = (p,p−2;0,p), x' = x + (p−2)/p | PROUVÉ |
| Λρ(T) = ρ(T)Λ, Λρ(P) = ρ(P')Λ ; points de base ∞, 1/p | LEAN |
| Théorème cœur + flancs (Adm ⇒ J(A) = u⁻¹Σ(B)), défaut τ̄ = J(Lᵖ) ou −u⁻¹τ = u⁻¹J(L⁻ᵖ) (toriques T(2,p)) | LEAN |
| A_p = H·∞ ∪ H·(1/p) (exhaustivité des flancs) | CALCULÉ (N ≤ 3000, p ≤ 12) ; CONJECTURÉ |
| Équivalence avec « M/e ∈ ⟨S,T^p⟩·∞ » | PROUVÉ (groupes) ; CALCULÉ (conventions de flancs, 0 désaccord) |
| Toute coïncidence torique m = p a E ~ (1,p−1,p−1) ; 1029/1029 produites | CALCULÉ |
| Unicité de la classe torique parmi trace m² | CALCULÉ (m ≤ 24) |
| 516/605 classes (s<30000) toriques expliquées ; 256 des 345 restantes ; s<3000 : 23 des 38 restantes | CALCULÉ |
| Les 89 non toriques : m=6 (3,3,3) 71 par la graine m=6 (LEAN : six_laurent) ; m=3 (9) 10, m=4 (1,1,7) 8 par graines | CALCULÉ (instances m=3, m=4 non formalisées) |
| F1–F9 instances du cœur | CALCULÉ (p = 5,6,7) |
| Théorème général de la graine | LEAN |
| Graine scalaire m=2 (toute paire (g,g)) ; graine m=6 = (u²+u⁻²)Λ₃ | LEAN |
| Famille dorée = p = 1, Λ₁ = ρ(T⁻¹) | LEAN ; surjectivité PROUVÉ (papier, class number 1) |
| Prop. 1 note 59 (tr ρ(TP_c) = 2 − JJ̄) | relue, correcte ; contrôlée (6 pointes) ; Lean par le coordinateur |
| Lien avec τ(γ)J(γ) = N₆Σ(γγ̄) (Mech.lean) | OUVERT |

Fichiers Lean (tous exit 0, axiomes standard) : `lean/Coeur.lean`, `lean/Coeur2.lean`, `lean/Seed.lean` (+ copies).
