# Piste MK : surface de Markoff, plongements et groupe des classes

Agent MK, 30/12/2026. Rien n'a été commité et aucun fichier existant n'a été modifié. Tout est dans `MK/`.

Étiquettes : **démontré** (preuve écrite ici), **calculé**, **conjecture**.

Notations :
- D = 153 665 = 5·73·421, K = ℚ(√D), O = O_K, Cl(O) = ℤ/22 × ℤ/2 (PARI, `bnfinit`).
- ξ = −392 + √D est l'unité fondamentale ; elle est de norme −1 (PARI).
- X ∈ M₂(ℤ) avec det X = −1 et tr X = x = −784. G ∈ SL₂(ℤ), y = tr G, z = tr XG.
- **Convention de classe** : à X = (a b; c d) on associe 𝔞 = ℤc + ℤ(ξ − a), le vecteur ligne propre de X.
  - Avec cette convention, le témoin est en (18,1), les jumelles (1,9,11,2,2) en (8,1), le miroir en (14,1), le cousin en (11,0), (1,4,8,3,5) en (16,0) et (1,27,27) en (0,1) (**calculé**, constant sur chaque classe).
  - W2 utilisait la convention inverse : (4,1) = −(18,1) et (14,1) = −(8,1).

## 1. Relation de Fricke pour (det X, det G) = (−1, 1)

**Démontré.**
- On a κ := tr(XGX⁻¹G⁻¹) = −x² + y² − z² + xyz − 2.
  - *Preuve.* Avec X⁻¹ = −(xI − X) et G⁻¹ = yI − G, on développe tr(XG(xI − X)(yI − G)) par Cayley–Hamilton.
  - En général, tr[A,B] = (b x² + a y² + z² − xyz − 2ab)/(ab), où a = det A et b = det B.
- On a aussi :
  - (x² + 4)(y² − 4) − (2z − xy)² = 4(κ − 2) ;
  - le déterminant de Gram de W2 vaut g := (κ − 2)/4 ;
  - le discriminant de l'ordre ℤ⟨1, X, G, XG⟩ est −(κ − 2)².
- **Calculé** (`t1_fricke.py`) : 20 000 paires aléatoires, 0 échec. On retrouve κ = −1 788 302 et g = −447 076 pour le témoin, κ = 557 426 et g = 139 356 pour les jumelles.
- **Fibre.** À x fixé, l'équation se lit N_{ℤ[ξ]}(y + zξ) = κ + 2 + x². C'est une conique, une équation de norme dans ℤ[ξ].

## 2. Le critère (théorème MK1, démontré)

**Préliminaire.** Pour toute classe de mot avec m = 28, ℤ² est un O-module, parce qu'un X admissible vérifie X ≡ I (mod 2).
- Identifions ℚ² à K par 𝔞. Alors End_ℚ(K) = K ⊕ Kσ, où σ est la conjugaison.
- L'élément φ = α + βσ a pour trace Tr α et pour déterminant N(α) − N(β). X correspond à la multiplication par ξ.
- On a End(𝔞) ∩ Kσ = 𝔟σ, avec 𝔟 = 𝔞/𝔞̄, de norme 1 et de classe 2[𝔞].

**Théorème MK1.** Soit g ≠ 0, c'est-à-dire X et G ne commutent pas.
- tr G = y et tr XG = z imposent α = y/2 + (z + 392y)/(2√D).
- Les G ∈ SL₂(ℤ) qui ont ces traces correspondent bijectivement aux γ ∈ K (avec β = γ/√D) tels que :
  - (i) N(γ) = −g ;
  - (ii) v ↦ αv + (γ/√D)v̄ envoie 𝔞 dans 𝔞.
- La condition (ii) force γ ∈ 𝔟, car γσ = WG − (yW + (z + 392y)I)/2 avec W = X + 392I et z ≡ y (mod 2). De plus, (ii) ne dépend que de γ modulo √D𝔟.

**Conséquence : un test exact et fini.** Le couple (y, z) est réalisable dans la classe [𝔞] si et seulement si les trois conditions suivantes sont remplies :
- il existe un idéal entier 𝔠 de norme |g| tel que 𝔟𝔠 = (γ) soit principal (on peut prendre N(γ) = −g, puisque N ξ = −1) ;
- γ ou −γ vérifie (ii) ;
- (ε² ≡ −1 mod √D, donc ε^{2k}γ ≡ ±γ.)

**Corollaire, condition de classe nécessaire.** Il faut que −2[𝔞] soit la classe d'un idéal de norme |g|.
- Cette condition n'est **pas suffisante** (**calculé**, `t3_classes.py`) :
  - 733 cas « réalisable », 1 595 cas « classe OK mais non réalisable », 0 cas « réalisable sans la condition de classe ».
  - Le reste est une congruence modulo √D, de type ray class.

**Pompes (théorème MK2, démontré).** G stabilise (X − I)ℤ², c'est-à-dire que c'est une pompe bilatérale au sens de PU, si et seulement si γ ∈ 𝔫𝔟, avec 𝔫 = ((ξ − 1)/2) principal de norme 196.
- *Preuve.* (X − I)⁻¹G(X − I) − G = −(γ/((ξ − 1)/2))σ.
- Donc, pour toute paire-pompe, **m² = 784 divise κ − 2**, et la condition nécessaire devient : −2[𝔞] contient un idéal de norme h := |κ − 2|/784.
- **Calculé** : l'équivalence est vérifiée sur 18 solutions sur 18 (`t11_pumpchar.py`), et 196 | g sur tous les points-sols.

**Validation (calculé, `t2_check.py`).**
- Les faits de W2 sont retrouvés exactement, et désormais par une preuve, plus seulement par recherche bornée :
  - le témoin réalise (34, 44) et non (34, −44) ;
  - les jumelles et le miroir réalisent (34, −44) et non (34, 44).
- Direction nécessaire : 450 paires aléatoires sur 450.
- **Explication de W2a (démontré + PARI)** :
  - h = 2281 pour le point du témoin, et 𝔭₂₂₈₁ est de classe ±(8,0) = ∓2·(18,1). La cible des jumelles, −2·(8,1) = (6,0), n'en fait pas partie.
  - Symétriquement, h = 79 pour le point des jumelles, avec 𝔭₇₉ dans ±(6,0).
  - Sans la condition de pompe, (6,0) figure bien parmi les classes de norme 447 076. Le non des jumelles vient alors de la congruence mod √D.

## 3. Une limite structurelle (proposition MK3, démontrée)

**Énoncé.** La réalisabilité, libre ou par une pompe, ne dépend que de la classe de GL₂(ℤ)-conjugaison de X.
- Les X admissibles d'une classe forment **une seule** orbite sous la conjugaison par Γ₀(28)± (la droite propre de −1 mod 28 doit être e₁).
- Donc, dès qu'un point (y, z) est réalisé par une pompe dans la classe, **chaque** couple admissible (n, Y) de la classe porte une pompe de mêmes traces.
- **Calculé** (`t9_twins.py`) : le point (34, 44) du cœur du témoin est porté par des couples du témoin où d₂ vaut 16 800, 126 480, −420 000, etc.
- Conséquence : **aucune condition sur (x, y, z, κ) ne peut distinguer un sol d'un non-sol dans une même classe**. Ces invariants ne voient que la classe d'idéaux, et l'agent F a montré que la classe ne prédit pas la fertilité.

## 4. Les points-sols face aux jumelles (calculé, `t5`, `t8`, `t9`, `t12`)

**Collecte.** Sur les 30 à 60 premiers sols de chaque classe, on cherche les pompes neutres par insertion de blocs (méthode PU, mots V de longueur 2 avec entrées ≤ 30 et de longueur 4 avec entrées ≤ 6–7). On teste ensuite la réalisabilité par une pompe dans chacune des 44 classes.

| Classe | Points (sol, pompe neutre) | Réalisables par pompe chez les jumelles |
| --- | --- | --- |
| témoin | 39 | **3** (h = 17·23·3906169·4400839, etc. : au moins 3 premiers décomposés) |
| (1,4,8,3,5) | 7 + 11 | 0 |
| (1,27,27) | 91 | **45** |
| cousin | 0 | aucune pompe neutre trouvée |

- Le cousin n'a aucune pompe bilatérale neutre parmi 3 392 pompes bilatérales testées : c'est un résultat négatif de la méthode.
- **Quand h est premier**, ou de la forme premier × petits facteurs, la classe interdit le point aux jumelles. C'est le cas des petits cœurs, comme 85 avec h = 2281.
- **Quand h a plusieurs premiers décomposés**, les classes de norme h couvrent beaucoup de classes, et les jumelles réalisent le point.
- **Les jumelles n'y ont pas de zéro.** Aux points réalisables, les pompes des jumelles en (3769, 2785), (7349, 1787) et (2531, 918) ne sont pas neutres : d₂ = −122 880, puis ≈ 10²¹, etc. Par MK3 et S2, aucun couple jumeau avec n ≤ 10¹¹ n'a d'ailleurs de zéro.

**Conclusion.** Le critère ne fournit **pas** de raison structurelle de stérilité, car l'ensemble des points-sols rencontre l'ensemble des points des jumelles. Il explique exactement l'obstruction de W2, mais celle-ci ne vaut que point par point.

## 5. Littérature (vérifiée en ligne)

**Hasse et Brauer–Manin.**
- A. Ghosh, P. Sarnak, « Integral points on Markoff type cubic surfaces », Invent. Math. 229 (2022), arXiv:1706.06712 (https://arxiv.org/abs/1706.06712). Le résumé énonce que le principe de Hasse vaut pour presque tout k, qu'il échoue pour une infinité de k, et que le nombre d'orbites est fini, pour x² + y² + z² − xyz = k.
- J.-L. Colliot-Thélène, D. Wei, F. Xu, « Brauer–Manin obstruction for Markoff surfaces », Ann. Sc. Norm. Super. Pisa (5) 21 (2020), arXiv:1808.01584. Les échecs de Ghosh–Sarnak, de forme k − 4 = r·v², s'expliquent par Brauer–Manin, éventuellement combiné à la théorie de la réduction.
- H. Mishra (appendice de V. Y. Wang), « Integral Hasse principle for Markoff type cubic surfaces », arXiv:2408.06846. Il donne la borne #E(A) ≪ A/(log A)^{2−ε}.
- **Ces résultats ne s'appliquent pas**, pour trois raisons :
  - notre surface est la forme tordue −x² + y² − z² + xyz, car det X = −1 ;
  - x est fixé, et la fibre est une conique de norme, dont les points entiers existent ici ;
  - la question porte sur le relèvement en paires de matrices avec X dans une classe donnée, que le principe de Hasse ne voit pas.

**Plongements dans des ordres de quaternions.**
- B. Linowitz, « Selectivity in Quaternion Algebras », arXiv:1005.5326 (2010–2011). Il rappelle le théorème de Chinburg–Friedman : un ordre quadratique se plonge dans tous les ordres maximaux, ou dans exactement la moitié des types, avec un critère de Frobenius. Je n'ai pas relu l'article original de Chinburg–Friedman.
- Dans M₂(ℚ) sur ℤ, il n'y a qu'un type d'ordre d'Eichler par niveau, donc cette sélectivité est vide. Ce qui joue ici, c'est la classe de 𝔞 (Latimer–MacDuffee), et MK1 la traite directement.

## Fichiers

`mklib.py` (critère exact `realise`, classes), `t1_fricke.py` … `t12_twins_witpts.py` et leurs sorties `.txt`, `soilpoints*.txt`.

## Résumé (10 lignes)

1. (Démontré) Pour det X = −1 et det G = 1 : tr[X,G] = −x² + y² − z² + xyz − 2. Le Gram de W2 vaut (κ − 2)/4, et disc ℤ⟨X, G⟩ = −(κ − 2)².
2. (Démontré) Pour X fixé, les G ∈ SL₂ℤ de traces (y, z) correspondent aux γ ∈ 𝔟 = 𝔞/𝔞̄ avec N(γ) = −g et une congruence mod √D : c'est un test exact et fini (théorème MK1).
3. (Démontré) Condition nécessaire : −2[𝔞] contient un idéal de norme |g|. (Calculé) Elle n'est pas suffisante, la congruence mod √D compte.
4. (Démontré) G est une pompe bilatérale ⟺ γ ∈ ((ξ − 1)/2)𝔟. Donc 784 | κ − 2, et la condition devient : −2[𝔞] contient un idéal de norme |κ − 2|/784.
5. (Démontré + PARI) Cela prouve la conjecture W2a : 𝔭₂₂₈₁ ∈ ±(8,0) pour le témoin, et la cible (6,0) des jumelles n'y est pas. Les faits de W2 sont retrouvés exactement.
6. (Démontré) La réalisabilité ne dépend que de la classe de X ; chaque couple admissible de la classe porte alors une pompe de mêmes traces.
7. Conséquence : aucun invariant (x, y, z, κ) ne sépare sols et non-sols dans une classe.
8. (Calculé) Les jumelles réalisent par pompe 45 des 91 points-sols de (1,27,27) et 3 des 39 du témoin, ceux où h a plusieurs premiers décomposés. Elles n'en réalisent aucun de (1,4,8,3,5).
9. (Calculé) À ces points, les pompes des jumelles ne sont pas neutres (d₂ ≠ 0), ce qui est cohérent avec S2 (n ≤ 10¹¹). Il n'y a donc pas de raison structurelle de stérilité par cette voie ; l'obstruction de W2 est seulement ponctuelle.
10. Ghosh–Sarnak, Colliot-Thélène–Wei–Xu et Mishra portent sur x² + y² + z² − xyz = k et sur l'existence de points entiers : cela ne s'applique pas ici. Chinburg–Friedman n'a été vu qu'à travers Linowitz. 0 ∉ L reste ouvert.
