# Q-lean — pont avec les rationnels quantiques (Morier-Genoud–Ovsienko)

Fichier : `QRational.lean` (`import Mirror`). Compile : exit 0, 0 erreur, pas de `sorryAx`
(axiomes : propext, Classical.choice, Quot.sound).

Normalisation trouvée (q = u²) : `Cq = diag(1, u)`, et `u · Cq ρ(T) Cq⁻¹ = T_q = (q,1;0,1)`,
`u · Cq ρ(S) Cq⁻¹ = S_q = (0,-1;q,0)`. Scalaire `lamQ g = u^(somme des exposants de g)`.

* `Tq_act`, `Sq_act` : `T_q(X,Y) = (qX+Y, Y)` et `S_q(X,Y) = (-Y, qX)` (récurrences MGO
  `[x+1]_q = q[x]_q + 1`, `[-1/x]_q = -1/(q[x]_q)`).
* `conj_rep` : `lamQ g • (Cq ρ_u(g)) = M_q(g) Cq` pour tout mot `g` (récurrence sur le mot).
* `vec_rep` : si `v = ρ_u(g) e₁`, alors `lamQ g • (v₀, u v₁) = M_q(g) e₁`.
* `det_zero` : `v₀ · (M_q(g)e₁)₁ = u v₁ · (M_q(g)e₁)₀`, i.e. `[g·∞]_q = v₀ / (u v₁)`.

`Mq` : `FreeGroup.lift` vers les unités de `Matrix (Fin 2) (Fin 2) K` (`TqU`, `SqU` avec inverses explicites).
