# Note 59 — Translations fractionnaires quantiques (28 décembre 2026, brouillon non publié)

> **Archive, 28 décembre 2026.** Brouillon. Une correction : la famille dorée est le cas $p=1$, une translation de $-1$ ; la « translation 0 » du brouillon est le cas $p=2$. Le critère est vérifié par Lean : [`LambdaCriterion.lean`](../../lean/LambdaCriterion.lean).

**Proposition 1 (PROUVÉ sur papier ; contrôlé avec sympy).** Soit P_c = gTg⁻¹, c = a/n = g·∞, g=(A,B;C,D) (entrées de ρ(g)).
tr ρ(T P_c) = 2 − J(c)·J̄(c), J(c) = C − δD = polynôme de Jones de n/(−a) à unité près, barre u ↔ u⁻¹.
Preuve. ρ(T) − u⁻¹ = e₁ℓ avec ℓ=(δ,1). Donc tr ρ(TP_c) = 2u⁻² + 2u⁻¹δ + (ℓρ(g)e₁)(ℓρ(g)⁻¹e₁) = 2 + (C+δA)(δD−C).
Enfin J̄ = C̄+δD̄ = C+δA par `Sig_bar` (Golden.lean) : C̄−C = δ(A−D̄). ∎

**Corollaire (PROUVÉ, avec un fait classique : Fricke–Vogt).** Il existe Λ inversible sur ℚ(u) avec Λρ(T)=ρ(T)Λ et
Λρ(P_c)=ρ(P_c')Λ ssi J(c)J̄(c)=J(c')J̄(c'). C'est le cas dès que les deux nœuds ont le même Jones, au miroir près.
(Irréductibilité : JJ̄ ≠ 0 et ≠ −δ², car JJ̄ = n² en u=1.)

**Construction de coïncidences (PROUVÉ, même lemme `assemble` que Coeur.lean).** Une "graine" est X = ρ(g₁)K₀ − uʲρ(g₂)
qui commute à ρ(T) et entrelace P_c et P_c' ; elle donne une coïncidence pour chaque g de ⟨T,P_c⟩.

**CALCULÉ (mod 2^61−1, deux points).** Graines trouvées (c.py), m ≤ 15 : translation 0 (m=2, X scalaire : tout SL₂(ℤ), z=±5, ±11 dorés),
1/3 et 1/2 et (p−2)/p (théorème du cœur), 1/3 à l'échelle m=6 (graine dorée z=−5, bouts 1/3, 2/9, 4/9…), 1/7 et 4/11 (bouts 2/7, 3/7 ; 2/11…5/11 : défaut non torique).
943 : JJ̄ égaux pour 173/196 et 168/332, donc translations quantiques 23/943 = 1/41 et 164/943 = 4/23 (existence de Λ ; graine non cherchée).
**OUVERT** : toute coïncidence JS vient-elle d'une graine ? quelles translations ont une graine ? couverture du recensement.

## Λ explicite (PROUVÉ sur papier, contrôlé avec sympy : expl.py, 5 cas positifs, 3 témoins négatifs)
Base propre commune de ρ(T) : e₁ (valeur propre u), w₋=(1,−δ) (valeur propre u⁻¹). Alors
**Λ = diag( J̄(c')Σ(c) , J̄(c)Σ(c') )** dans la base (e₁, w₋).
Preuve. Λ commute à ρ(T) (valeurs propres distinctes) ssi Λ est diagonale dans cette base. Dans cette base ρ(g)e₁ = (J̄, −Σ)/δ et
ρ(g)w₋ = ((δ²+JJ̄)/Σ, −J)/δ (déterminant 1). Λ envoie la 1re droite propre de P_c sur celle de P_c' ssi α/β = J̄'Σ/(J̄Σ') ;
la seconde ssi, de plus, JJ̄ = J'J̄'. Condition nécessaire et suffisante. Σ, J, J̄ ≠ 0 car valent ±n en u=1. ∎
Ni Fricke–Vogt ni semi-simplicité ne sont nécessaires. Insensible aux unités : J → ±u^k J laisse JJ̄ inchangé.
