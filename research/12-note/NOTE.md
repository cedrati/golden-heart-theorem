# Note pour une première relecture

*Olivier Cedrati et Claude (Anthropic), 30 décembre 2026. Brouillon de travail, destiné à préparer une note courte pour des spécialistes. Chaque énoncé porte son statut : **Lean** (vérifié par Lean), **preuve écrite**, **calculé**, **conjecture** ou **interprétation**. Aucun humain n'a encore relu ce travail.*

## Préambule : les ombres et l'objet

Tout ce travail regarde un seul objet par ses ombres. Un nœud projette un polynôme (Jones), une fraction en projette un autre (son dénominateur quantique), et une coïncidence est le moment où les deux ombres se superposent. Ce n'est qu'aujourd'hui que l'objet lui-même est apparu : **une tresse à trois brins et son reflet dans un miroir**, vus à travers la représentation de Burau (**Lean**). Les formes modulaires, les sommes de Dedekind, la géodésique sur X₀(28) sont d'autres ombres du même objet. (L'image de la caverne est une **interprétation**, pas un résultat.)

## 1. Le problème

Un nœud rationnel a un polynôme de Jones J ; une fraction a un dénominateur quantique Σ (au sens de Morier-Genoud et Ovsienko, avec q = u²). On cherche les **coïncidences** J(A) = u⁻¹ Σ(B).

## 2. Les deux théorèmes

- **Le théorème du cœur d'or** (**Lean**). Une matrice Λ qui agit comme une translation fractionnaire de pas (p − 2)/p construit des familles infinies de coïncidences ; le nombre d'or est le cas p = 1, et toutes les coïncidences dorées en viennent.
- **Toute coïncidence lance une famille infinie** (**Lean**, `Germination.lean`), pour tout dénominateur supérieur à 2.

## 3. Le recensement et la question ouverte

- Chaque coïncidence a un « ADN » h, une classe de matrices de trace −m², avec m = a − b. Pour m de 1 à 34 : **1 309 classes, 166 fertiles, 1 141 stériles** (certificats **Lean**), et **2 ouvertes**, les jumelles (1,9,11,2,2) et (1,2,2,11,9), de m = 28.
- Une coïncidence force un entier d₂(c) à s'annuler. La question devient : **d₂ s'annule-t-il un jour pour les jumelles ?**
- **Réduction** (**preuve écrite**, agent MF) : la question se ramène à une seule orbite et à une seule équation : existe-t-il γ ∈ Γ′ tel que C̃_γ(f₁) = −d₂(f₁), avec f₁ = (−5, 17) et d₂(f₁) = ±1680 ?

## 4. Ce qui est établi sur les jumelles

| Résultat | Statut |
| --- | --- |
| Loi modulo 7 : d₂ n ≡ 2 − 4n² (mod 7), donc un zéro exige n ≡ ±2 (mod 7) | **Lean** (`L7Mod7.lean`) |
| Parité : une somme du mot paire rend la classe stérile (571 classes) ; les jumelles y échappent | **Lean** (`E2Bridge.lean`) |
| Zéro double en u = 1, miroir d₂(E·c) = −d₂(c) | **Lean** (`DoubleZero.lean`, `Mirror.lean`) |
| Aucun zéro pour n ≤ 10¹¹ (516 767 887 candidats par classe) | **Calculé** ; complétude : **preuve écrite** (agent CP) |
| Suite infinie de quasi-zéros [−8; 1, 6, 2, (1,1,2,1,2,2)ʲ] où d₂ = ±1680, et deux familles infinies où \|d₂\| ≥ 1680 sans niveau 2 à 8 × 1680 | **Lean** (`GapFamilies.lean`) |
| ρ est la représentation de Burau de B₃ en t = −u² ; K₀ est un miroir | **Lean** (`Burau.lean`) ; miroir : **preuve écrite** |
| Le polynôme d'Alexander de la tresse de la classe est le carré de la trace palindrome du §9 | **Preuve écrite**, vérifiée sur 10 classes |
| d₂ varie par un cocycle purement Eisenstein (aucune forme parabolique) ; c'est une forme modulaire quantique de poids 4 | **Calculé** |

## 5. Ce qui ne marche pas (résultats négatifs)

Chacun a été testé avec un contrôle sur les classes fertiles :
- **les congruences** : aucune n'exclut le zéro, sur 22 modules (agent QC2) ;
- **les formes modulaires** : la partie Eisenstein est la même pour les jumelles et pour des classes fertiles (MF, MU) ;
- **la taille** : le terme principal ne domine que très loin, alors que les compensations se font tout près (AR) ;
- **les trous de niveaux** : les classes fertiles en ont aussi (GAP) ;
- **les invariants de tresses** : composantes, enlacements, Garside, volume, spectre cyclotomique (B3) ;
- **les invariants locaux et les groupes de classes** : ils donnent la même réponse que pour des classes fertiles (**preuve écrite**).

Si les jumelles sont stériles, la raison est **globale**.

## 6. Conjectures et pistes

- **Conjecture principale.** Pour la classe (1,9,11,2,2), d₂(c) ≠ 0 pour tout c admissible ; plus précisément |d₂(c)| ≥ 1680.
- **Rigidité** (**interprétation**). Dans les classes fertiles, chaque zéro trouvé vient avec une symétrie de plus (**calculé**) ; les jumelles n'en ont pas : les matrices qui commutent avec E sont les ±Eᵏ (**preuve écrite**). Une preuve dirait peut-être : pas de symétrie cachée, donc pas de sol.
- **Un « indice de torsion »** (**conjecture**). Chercher un invariant global de la tresse de chaque classe (signature, invariant de Rademacher) qui vaudrait 0 pour les classes fertiles et ne serait pas nul pour les jumelles.
- **Les quasi-zéros** (**conjecture** GAP2). Chaque niveau serait une réunion finie d'orbites d'un groupe de symétries de d₂ ; tous les points à ±1680 viendraient d'un nombre fini de « vis ».
- **Un signal statistique** (**calculé**). Les petites valeurs de d₂ sont environ 9 fois plus rares chez les jumelles ; à calculer pour toutes les classes.
- **Prédire avant de calculer : fait, critère réfuté.** Le critère des tresses trouvé après coup (agent B3) a été testé de m = 35 à 50 avec des prédictions gelées d'avance (agent [PR](../11-parallel-agents/PR/REPORT.md)) : les deux seules classes qu'il prédisait stériles sont fertiles (calculé, coïncidences vérifiées exactement).
- **De nouvelles jumelles candidates** (calculé dans les bornes ; stérilité **conjecturale**) : (1,2,11,13,2) et son miroir pour m = 35, de même forme que les jumelles de m = 28, et (1,1,5)³ pour m = 42. Elles appuient l'idée que le phénomène est général.
- **Pas d'indice de torsion de type signature** (agent [TI](../11-parallel-agents/TI/REPORT.md), preuve écrite) : l'amphichiralité annule Rademacher, Meyer, η et les signatures pour toutes les classes. Si quelque chose sépare les jumelles, c'est arithmétique.

## 6 bis. Le pont avec Cedra (piste pour une prochaine session)

[Cedra](https://github.com/cedrati/cedra), le premier projet, a lui aussi des **jumelles** : deux quasicristaux A et B qui ont exactement la même diffraction (ils sont identiques vus **deux points à la fois**) et que seuls les motifs **trois points à la fois** distinguent. Le parallèle avec nos jumelles (**interprétation**) :

| | Cedra | Le cœur d'or |
| --- | --- | --- |
| Les jumelles | deux quasicristaux A et B | les classes (1,9,11,2,2) et (1,2,2,11,9), à côté de classes fertiles |
| Ce qui est identique | la diffraction (corrélations deux à deux) | les invariants locaux, et la même partie Eisenstein que des classes fertiles |
| Ce qui les distingue | les motifs à trois points | les zéros de d₂, qu'aucun invariant testé ne voit |

- **Piste « trois points »** (**conjecture**). Les invariants testés jusqu'ici (traces, formes quadratiques, congruences) ressemblent à des invariants à deux points. Or d₂ est fait de sommes de Dedekind **cubiques**, et la quasi-annulation à 1680 oppose un terme cubique et une forme quadratique. L'invariant qui sépare les jumelles est peut-être une corrélation à trois points : corrélations triples des valeurs de d₂, ou produits triples de vecteurs quantiques. À tester avec le contrôle habituel sur les classes fertiles. **Testé le 30/12 (agent [TP](../11-parallel-agents/TP/REPORT.md)) : négatif.** Il n'y a pas d'homométrie : les statistiques à un et deux points séparent déjà les jumelles des classes fertiles, mais elles voient la classe, pas le zéro (calculé).
- **Le nombre d'or et les fractions continues** (**interprétation**). Cedra part d'un nombre presque égal à 1/φ, irrationnel, dont le mot sturmien ne se répète jamais ; le cœur d'or a le nombre d'or comme cas p = 1, et nos quasi-zéros suivent une fraction continue **périodique**, (1,1,2,1,2,2)ʲ, autour des points fixes quadratiques de E. Deux faces d'une même question : comment un ordre peut ne jamais se refermer sur un point précis.
- **Le spectre** (**interprétation**). Dans Cedra, un électron voit la différence entre A et B (sa densité de niveaux change). Ici, le pont Selberg–Gutzwiller (voir [QUESTIONS.fr.md](../../QUESTIONS.fr.md)) suggère de même que le spectre pourrait séparer ce que les invariants locaux ne voient pas.
- Voir aussi [Homometry](https://github.com/cedrati/Homometry), projet frère de Cedra, et [jones-rational-coincidences](https://github.com/cedrati/jones-rational-coincidences), d'où le cœur d'or est parti.

## 7. Ce que nous demandons à un relecteur

1. Les deux théorèmes du §2 sont-ils nouveaux ? (Notre recherche bibliographique est limitée : voir [PRIOR-WORK.md](../../PRIOR-WORK.md).)
2. La réduction du §3 et la question du §6 sont-elles connues sous une autre forme, dans la théorie des sommes de Dedekind, des formes modulaires quantiques ou des tresses ?
3. Voit-on un invariant global qui sépare les jumelles du témoin fertile (1,1,1,2,1,2,1,2,6) ?

## Où trouver quoi

- [THEOREM.fr.md](../../THEOREM.fr.md) : les énoncés et les preuves, §9 et §10 pour les jumelles.
- [lean/](../../lean/README.md) : 46 fichiers, compilés depuis un dossier vide, sans `sorry` ni `native_decide`.
- [QUESTIONS.fr.md](../../QUESTIONS.fr.md) : la question centrale et les questions qui l'entourent.
- [11-parallel-agents/](../11-parallel-agents/README.md) : toutes les pistes, y compris celles qui ont échoué.
