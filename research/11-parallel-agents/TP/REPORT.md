# Piste TP : des invariants « à trois points » séparent-ils les jumelles ?

Agent TP, 30/12/2026. Rien n'est commité ; seuls des fichiers neufs dans `TP/`. Les scripts importent `../GAP/gaplib.py` (donc AR, MU, MF).
Étiquettes : **preuve écrite**, **calculé** (exact ou flottant, dans les bornes dites), **conjecture**, **interprétation**.

*(Rapport écrit au fur et à mesure ; complet.)*

## 0. Cadre et critères fixés avant tout calcul

- **Analogie Cedra** (**interprétation**) : deux quasicristaux homométriques ont la même diffraction |F(k)|² (statistique à deux points) ; seule la phase du bispectre F(k₁)F(k₂)F̄(k₁+k₂) (trois points) les distingue.
- **Classes indépendantes disponibles** (**calculé**, données GAP n ≤ 10⁹) : le miroir (1,2,2,11,9) a **exactement** les mêmes couples (n, d₂) que les jumelles, et (1,5,3,8,4) exactement ceux de (1,4,8,3,5). Tout invariant statistique vaut donc la même chose sur les deux jumelles, et il ne reste que **3 contrôles fertiles indépendants** : le témoin (1,1,1,2,1,2,1,2,6) (orbite t = ±1, unité 1680), (1,4,8,3,5) (t = ±1, unité 1680) et la cousine (2,2,5,5,5) (t = ±2, unité 336). Contrôles secondaires (stériles pour une raison locale, la loi mod 7) : orbites t = ±1, ±3 des jumelles.
- **Critère de séparation** (fixé d'avance) : une statistique X sépare si la valeur des jumelles est hors de l'intervalle [min, max] des trois classes fertiles, avec un écart supérieur à 3 erreurs-types (bootstrap). Une statistique « homométrique » est une statistique de paires où les jumelles sont **dans** cet intervalle. L'analogie Cedra n'est pertinente que si l'on trouve **à la fois** une statistique de paires homométrique et une statistique triple qui sépare, après la même normalisation.
- **Sur-ajustement** : avec 3 contrôles, une statistique choisie parmi beaucoup sépare par hasard. Toutes les statistiques testées sont listées ci-dessous avant calcul ; aucune n'est ajoutée après avoir vu la valeur des jumelles sans être signalée comme telle.

**Liste fixée d'avance** (`tp2_stats.py`) : s = d₂·signe(n), r = s/(2|n|), ρ = r/médiane|r|, σ = signe(s), θ = log|L₁/L₂|/(2 log λ) ∈ [−1/2, 1/2) (la phase de l'orbite, E-invariante mod 1).
- S1 (un point) : médiane |r|, P(|r| < 0,02), P(s > 0), P(|ρ| < 0,01) ;
- S2 (deux points, ordre de |n|) : c₂ = ⟨σᵢσᵢ₊₁⟩, corrélation de Spearman de |ρ| entre voisins ;
- S3 (deux points, « diffraction » en θ) : |F_w(k)|²/M, k = 1..4, pour w = σ et w = 1{|ρ| < 0,5} centré ;
- S4 (trois points, bispectre en θ) : b(k₁,k₂) = Re[F(k₁)F(k₂)F̄(k₁+k₂)]/M^{3/2}, (k₁,k₂) = (1,1), (1,2) ; invariant par translation de θ ;
- S5 (trois points, ordre de |n|) : c₃ = ⟨σᵢσᵢ₊₁σᵢ₊₂⟩.

## 1. Statistiques à un, deux et trois points (`tp1_data.py`, `tp2_stats.py`, sorties `tp1_data.txt`, `tp2_stats_1e7.txt`, `tp2_stats_1e8.txt`)

Données : **toute** l'orbite (un représentant par E-orbite, domaine de GAP2), |n| ≤ 10⁷ (≈ 17 200 points) et |n| ≤ 10⁸ (≈ 172 000 points) par classe ; d₂ flottant (BHK vectorisé, erreur ≲ 10⁻⁸Y², soit < 20 pour Y ≤ 44 000, négligeable devant l'unité 1680). Erreurs-types par bootstrap.

- **Calculé.** Les statistiques à un point séparent déjà (c'est le facteur 9 de GAP, retrouvé : P(|r| < 0,02) = 0,0026 contre 0,025 ; 0,026 ; 0,051).
- **Calculé : la « diffraction » en θ a de vrais pics.** |F(k)|²/M est multiplié par ≈ 10 quand M est multiplié par 10 (par exemple |F_σ(3)|²/M = 920 puis 9 386 chez les jumelles). Donc |F(k)| ∝ M : la loi de σ et des petites valeurs en fonction de θ est un **profil déterministe**, pas du bruit.
- **Calculé : ce profil est celui de la classe, pas de l'orbite.** Les trois orbites t = ±1, ±2, ±3 des jumelles ont le même profil à 1 % près (`tp4_profile_1e8.txt`), alors que les orbites t = ±1, ±3 sont stériles pour une raison locale (loi mod 7). **Interprétation** : ces statistiques voient la classe, pas la présence d'un zéro.
- **Calculé : pas d'homométrie.** Les statistiques de paires séparent déjà les jumelles des trois classes fertiles (critère du §0) : |F_σ(3)|²/M = 9 386 (± 127) contre 1 326, 1 751, 1 070 ; |F_petit(2)|²/M = 3 753 contre 330, 1 224, 518. La situation de Cedra (même diffraction, triples différents) **n'a pas lieu**.
- **Calculé, mais sans portée.** Un invariant triple sépare aussi : le bispectre b₁₂ (poids σ) vaut + 85 600 (± 7 700) chez les jumelles et − 63 400, − 36 400, − 22 500 chez les trois fertiles (signe opposé). Comme les paires séparent déjà, ce triple n'apporte rien de nouveau. De plus, 10 des 19 statistiques « séparent » à 10⁸, et chaque classe fertile se distingue aussi des deux autres sur beaucoup d'entre elles : ce sont des **empreintes de classe**, pas des critères de fertilité. Pour une statistique de signe quelconque, la probabilité que l'une des 4 classes ait un signe opposé aux 3 autres est déjà 1/2, et la probabilité que ce soit les jumelles est 1/8 ; parmi 19 statistiques, une telle « séparation » est attendue. **Négatif** pour le critère Cedra.
- **Calculé (négatif)** : dans l'ordre de |n|, c₂ et c₃ sont nuls (|·| < 0,01) pour les jumelles, le témoin et (1,4,8,3,5). La cousine fait exception (c₂ = 0,50, c₃ = − 0,10), sans doute à cause de couples de points de même |n| (non étudié).

## 2. Le profil en θ, en clair (`tp4_profile.py`, `tp4_profile_1e8.txt`) — observations a posteriori

- **Calculé.** Chez les jumelles, ⟨σ⟩ par douzième de θ vaut − 0,36, − 0,98, − 0,26, − 0,07, − 0,11, − 0,54 puis + 0,45, + 0,99, + 0,28, + 0,12, + 0,01, − 0,01 : à peu près **s(θ + 1/2) ≈ − s(θ)**. En Fourier, les harmoniques impaires dominent : |F(1)|, |F(3)|, |F(5)| = 0,264 ; 0,233 ; 0,107 contre |F(2)|, |F(4)|, |F(6)| = 0,048 ; 0,049 ; 0,040. Le rapport d'énergie pair/impair (k ≤ 6) vaut 0,047 (jumelles), 0,096 (témoin), 0,34 (1,4,8,3,5), 0,35 (cousine). **Ce critère est trouvé après coup** ; l'écart avec le témoin n'est que d'un facteur 2 : ce n'est pas une séparation.
- **Calculé.** La cousine a des phases exactement 0 ou ± 1 (en unités de π) et un profil symétrique en θ ↦ − θ : une symétrie de réflexion de la classe. Les autres classes n'en ont pas.
- **Conjecture (non testée).** L'anti-symétrie approchée par demi-tour en θ des jumelles serait l'ombre d'une anti-symétrie comme le g de GAP §5.3 (d₂(gu) = − d₂(u) sur 300 points). Mais g ne commute pas avec E (les seules matrices qui commutent sont les ± Eᵏ, **preuve écrite** de la NOTE) : il ne peut pas agir sur θ par une translation exacte. À vérifier.

## 3. Séparer la partie cubique et la partie quadratique (`tp3_split.py`, `tp3_split_1e7.txt`) — négatif

- Idée : d₂ = 1120[A(z,14Y) − A(14z,Y)] + P_cl, avec P_cl = Q_cl(z,Y) − 25 610 z³/Y. La partie Dedekind cubique est universelle (la même fonction H pour toutes les classes) ; P_cl est un rapport polynomial lisse, propre à la classe.
- **Calculé (négatif).** Dans les coordonnées de AR, les deux parties sont énormes et se compensent presque exactement : corr(r_lis, r_osc) = − 1,000 pour les 6 cas (− 0,996 pour la cousine), avec |r_lis| médian ≈ 2 800 contre |r| médian ≈ 10. La partie P_cl n'est pas une fonction de θ (0,3 % de la variance expliquée). Un modèle « parties indépendantes » donne P(|r| < 0,02) ≈ 0 au lieu de 0,0026. Cette décomposition naïve ne dit donc rien. Il faudrait retirer d'abord les termes polynomiaux des premiers maillons des chaînes BHK (non fait).

## 4. Produits triples des formes de classe (`tp5_forms.py`, `tp5_forms.txt`) — négatif

- Formes en coordonnées (z, Y) : Q = Q_cl, N = la forme E-invariante n, et q_E = Q∘E − Q (le cocycle de E). Le produit triple det(Q, N, q_E) (déterminant des coefficients) est SL₂-invariant (**preuve écrite** : SL₂ agit sur les formes quadratiques avec un déterminant 1). Liste fixée : disc Q, disc N, B(Q, N) (deux points) ; det(Q, N, q_E), disc q_E, disc J(Q, N) (trois points).
- **Calculé (exact).** Les jumelles et leur miroir donnent des valeurs **différentes** (par exemple det(Q, N, q_E)/disc(N)^{3/2} ≈ 3,1·10¹⁶ contre 4,7·10¹⁵), de même que (1,4,8,3,5) et (1,5,3,8,4). Or ces paires ont exactement les mêmes valeurs de d₂ (§0). Ces quantités dépendent donc de la normalisation V_cl, c'est-à-dire de l'ambiguïté affine de Q_cl (QC) : **ce ne sont pas des invariants de classe**. Une vraie version « trois points » devrait d'abord quotienter par cette ambiguïté (non fait).
- **Calculé, curiosité.** disc J(Q, N) et disc q_E coïncident à 3·10⁻⁹ près en relatif, pour les 6 classes. **Interprétation** probable : E est très hyperbolique (λ ≈ 784), et q_E est alors presque proportionnel au jacobien de Q et N. Non démontré.

## 5. Motifs additifs dans l'ensemble des niveaux (`tp6_levels.py`, `tp6_levels.txt`) — négatif

- L = niveaux signés non nuls |k| ≤ 300 (n ≤ 10⁹, données GAP complètes). Paires : D₂ = part des (a, b) avec a − b ∈ L. Triples : Schur (a + b ∈ L) et progressions arithmétiques de 3 termes. On compare à 2 000 ensembles aléatoires de même cardinal.
- **Calculé.** Sur ces données, Schur = D₂ exactement. **Preuve écrite** : si L = − L et 0 ∉ L, (a, b) ↦ (a, − b) échange les deux comptages. Le test « triple » de Schur est donc ici un test de paires déguisé.
- **Calculé (négatif).** Tous les z-scores sont petits (|z| ≤ 1,1 pour les jumelles t = ±2 et les trois fertiles ; 2,0 au plus pour les petites orbites t = ±1, ±3 des jumelles, à 12 et 17 niveaux). Pour les motifs additifs, les ensembles de niveaux se comportent comme des ensembles aléatoires de même densité.

## 6. Bilan

- **Aucun invariant « à trois points » testé ne sépare les jumelles d'une manière qui ait du sens.** Il y a deux raisons :
  1. **Pas d'homométrie** (**calculé**). Contrairement à Cedra, les statistiques à un et deux points séparent déjà les jumelles des classes fertiles : la densité près de 0 (facteur 9) et la diffraction en θ. Quand une statistique triple sépare (le signe du bispectre b₁₂), elle n'ajoute rien. Ces statistiques sont des empreintes de classe : chaque classe fertile se distingue aussi des autres, et le profil des jumelles est le même sur leurs orbites t = ±1, ±3, stériles pour une raison locale.
  2. **Les objets triples naturels ne sont pas invariants** (**calculé**). Les produits triples des formes de classe changent entre les jumelles et leur miroir. Il faut d'abord quotienter par l'ambiguïté affine de Q_cl.
- **Nouveau (calculé).** La phase θ de l'orbite (la coordonnée E-invariante le long de l'axe de E) porte un profil déterministe de d₂ : de vrais pics de diffraction (|F| ∝ M). Les jumelles ont des harmoniques presque toutes impaires (s(θ + 1/2) ≈ − s(θ)) ; c'est une observation a posteriori, à un facteur 2 seulement du témoin.
- **Interprétation (Cedra).** L'analogie Cedra ne tient pas au niveau statistique : les jumelles ne sont pas « homométriques » à une classe fertile. Elle pourrait encore tenir au niveau des **classes elles-mêmes**, entre les jumelles et leur miroir, qui sont des jumelles exactes (mêmes valeurs de d₂ partout, comme deux structures de même diffraction). Mais alors c'est la paire jumelles / miroir qui est homométrique, et la question de la fertilité est ailleurs.
- **Pistes** (**conjecture**, non testées) : (i) une version invariante du produit triple, après quotient par l'action affine sur Q_cl et le changement de V_cl ; (ii) le lien entre l'anti-symétrie par demi-tour en θ et l'anti-symétrie g de GAP §5.3 ; (iii) le même profil en θ sur les 166 classes fertiles, en écrivant **avant** le calcul le critère « énergie paire/impaire < 0,06 ⇒ stérile », pour voir s'il prédit quelque chose (il a été trouvé après coup sur 4 classes).

## 7. Fichiers

| Fichier | Rôle |
| --- | --- |
| `tp1_data.py`, `tp1_data.txt`, `tp1_*.npz` | toute l’orbite (\|n\| ≤ 10⁷ et 10⁸), d₂ flottant, phase θ ; les `.npz` (44 Mo) se régénèrent en ≈ 12 min et peuvent rester hors du dépôt |
| `tp2_stats.py`, `tp2_stats_1e7.txt`, `tp2_stats_1e8.txt` | statistiques S1–S5, bootstrap (200 tirages à 10⁷, 60 à 10⁸), verdicts du critère §0 |
| `tp3_split.py`, `tp3_split_1e7.txt` | décomposition cubique / quadratique (négatif) |
| `tp4_profile.py`, `tp4_profile_1e8.txt` | profil en θ, phases invariantes |
| `tp5_forms.py`, `tp5_forms.txt` | produits triples des formes (négatif : pas invariants) |
| `tp6_levels.py`, `tp6_levels.txt` | motifs additifs dans les niveaux (négatif) |

Temps de calcul total ≈ 17 min (surtout `tp1_data.py`, ≈ 11 min).
