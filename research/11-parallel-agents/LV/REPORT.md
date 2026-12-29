# Piste LV : l'ensemble des niveaux L = {d₂/240} des jumelles

Agent LV, 29/12/2026. Rien n'est commité. Les scripts sont dans ce dossier ; ils lisent `../S2/small_*.txt` et importent `../S2/s2lib.py` et `../S2/s2classes.py`.
Étiquettes : **démontré (preuve écrite)**, **calculé**, **conjecture**.
Notations : (n, Y) comme chez S2, k = d₂/240, a = Y + 28, et cf(x) le développement en fraction continue régulière.

## 1. Les niveaux (calculé, `levels.py`)

| Classe (borne sur n) | Petits niveaux \|k\| (k signé quand c'est utile) |
| --- | --- |
| jumelles (10¹¹) | 7, 20, 34, 48, 50, 57, 63, 98, 99, 105, 127, 146, 153, 154, 167, 168, 174, 175, 182, 223, 237, 245, 252, 253, 281, 288, 300, 309, 344, 358, 365, 379, 391, 392 (34 niveaux ≤ 400) |
| (2,2,5,5,5) (10⁹) | 0, 28, 48, 70, 232, 279, 321, 349, 370, 392, … |
| (1,4,8,3,5) (10⁹) | 0, 2, 9, 16, 19, 21, 26, 28, 33, 37, 42, … |
| (1,1,1,2,1,2,1,2,6) (10⁹) | 0, 2, 5, 7, 14, 26, 33, 37, 40, 42, 44, 49, … |
| (1,27,27) (10⁹) | 0, 1617, 1701, 1752, 1820 seulement (\|d₂\| < 480 000) |

- Le miroir donne exactement les mêmes données que les jumelles.
- **L'ensemble des niveaux d'une classe fertile n'est pas « celui des jumelles plus 0 ».** Les ensembles sont différents : 2, 9 et 16 n'apparaissent que dans (1,4,8,3,5), et 7, 20 et 34 n'apparaissent pas dans (2,2,5,5,5).
- Les niveaux sont épars : 34 niveaux ≤ 400, alors que 172 valeurs sont permises par la loi mod 7 (138 valeurs permises n'apparaissent jamais).
- Chaque niveau observé est atteint de nombreuses fois (de 2 à 67 couples). Ce n'est pas la répartition qu'on aurait si les valeurs étaient tirées au hasard.

## 2. Lois de congruence (calculé sur toutes les données de S2, 0 exception)

- **k mod 7 est une fonction de n mod 7.**
  - Jumelles **et** (2,2,5,5,5), qui ont le même (m, t) : n ≡ 1, 2, 3, 4, 5, 6 donne k ≡ 6, 0, 6, 1, 0, 1.
  - (1,4,8,3,5), (1,1,1,2,1,2,1,2,6) et (1,27,27) suivent une autre table : n ≡ 1, …, 6 donne k ≡ 0, 2, 2, 5, 5, 0.
  - C'est la version en (n, Y) de la loi B3.
- **k mod 4 est une fonction de n mod 16, et cette table dépend de la classe** (`law2.py`).
  - Jumelles : n ≡ 1, 3, 5, 7, 9, 11, 13, 15 (mod 16) donne k ≡ 2, 3, 3, 0, 0, 1, 1, 2 (mod 4).
  - (2,2,5,5,5) : la table est différente, k ≡ 0 (mod 4) ⟺ n ≡ 5 ou 11 (mod 16).
  - Il n'y a pas de loi analogue mod 8 (ni mod 3, 5, 9, 11, 13 en n ou en (n, Y)).
- **Négatif.** Pour les jumelles, le niveau 0 exige n ≡ 2, 5 (mod 7) et n ≡ ±7 (mod 16). Ces deux conditions sont compatibles entre elles et avec la classe : les niveaux 168 et 252, multiples de 28, sont atteints. **Ces lois n'excluent donc pas 0.**
- **Négatif (`qftest.py`).** Aucun discriminant Δ ne convient parmi |Δ| ≤ 3000, Δ = D = 614 660, D/4 et 1152. Le critère testé est : « tous les niveaux ≤ 400 sont représentables (même non primitivement) par une forme de discriminant Δ ».
  - L n'est donc pas l'ensemble des valeurs d'une forme binaire de ce type.
  - Q(√5) et Q(√7) sont inclus dans ce test et sont exclus.
- Curiosité, non expliquée : n = 149 (niveau 7) et 149·391², ainsi que 809 (niveau −20) et 809·391², ont le même niveau. Mais 821·391² et 535·391² n'en héritent pas.

## 3. Mécanisme de la récurrence : fractions continues et « pompage » (le résultat principal)

- **Calculé (`cf.py`, `windows.py`).**
  - Pour |k| petit, cf(Y/n) et cf(a/n) ont un préfixe et un suffixe communs. Ils ne diffèrent que par des réécritures locales prises dans un petit répertoire universel, par exemple « 13,10,1,1,1 ↔ 10,1,1,1,11,1 » et « 11 ↔ 1,1,10 ».
  - Les quotients partiels sont petits (≤ 13 dans 75 % des cas), alors qu'un couple quelconque en a de grands.
  - Les réécritures internes sont les mêmes pour tous les niveaux : elles ne portent pas le niveau.
- **Calculé (`heads.py`, `additive.py`).** Le niveau est une fonction de (tête, queue), c'est-à-dire des 6 premiers et des 6 derniers quotients partiels de cf(Y/n) : 4 554 couples (tête, queue), dont 2 seulement sont ambigus.
  - La fonction n'est **pas** additive : le test des rectangles L(h₁,t₁) − L(h₁,t₂) − L(h₂,t₁) + L(h₂,t₂) = 0 échoue dans la majorité des cas.
  - Avec la queue seule, on obtient |k| mais pas son signe.
- **Familles de pompage (calculé, `pump.py`).** Avec A = (1,1,10,1) et B = (10,1,1,1), les mots H·A^(j+1)·C·B^j·T (ou H·B^j·C·B^j·T) restent dans la classe des jumelles, vérifient 28Y² + 786Y + 28 ≡ 0 (mod n) et gardent **exactement** le même d₂.
  - Niveau 34 : H = (0,1,2,2,1,1,1), C = (10,1,4), T = (7,1,2). On obtient n = 36 431, 42 679 535, 49 252 784 591, …, jusqu'à 1,0·10²⁶ (j = 0, …, 7).
  - Niveau 7 : départ en n = 628 469, jusqu'à n ≈ 1,3·10²¹.
  - Niveau −841 : départ en n = 14 038 165, jusqu'à n ≈ 2,5·10¹⁹.
  - n est multiplié à chaque pas par ≈ 1154 = λ², où λ + 1/λ = 34 = tr M(10,1,1,1).
  - Ce n'est ni parabolique (n croît géométriquement) ni ⟨E⟩ (tr E = −784). C'est une action bilatérale γ ↦ G₁ γ G₂ de matrices conjuguées à M(10,1,1,1).
- **Systématique (calculé, `pump4.py`).** On insère deux blocs de type (10,1,1,1) dans un mot de petit niveau, aux positions où le bloc apparaît déjà. Les 1 177 insertions qui donnent un point de la classe ont toutes **le même niveau** (0 différent, 0 « autre classe »).
- **Toutes les classes (calculé, `famfind.py`).** On cherche, dans les données, les paires de mots de même niveau qui ne diffèrent que par deux blocs insérés. On en trouve dans les quatre classes, avec des blocs propres à chaque classe :
  - jumelles : (1,1,10,1)/(10,1,1,1) ;
  - (1,1,1,2,1,2,1,2,6) : (7,1,2,1), de trace 34 elle aussi ;
  - (1,4,8,3,5) : (3,1,1,8)/(3,8,1,1) ;
  - (2,2,5,5,5) : (13,4,1)/(4,1,1).
  - **Le niveau 0 des classes fertiles est lui aussi porté par de telles familles** : par exemple 95 relations de ce type dans (2,2,5,5,5).
- **Conjecture LV1.** Chaque niveau est une réunion de familles de pompage, ce qui explique qu'il soit atteint une infinité de fois. Le niveau est un invariant de « cœur » (tête et queue), et le milieu est neutre.
  - Seul « constant pour j ≤ 7 » est calculé : l'invariance pour tout j n'est **pas** démontrée.
  - Piste de preuve : montrer que l'accroissement du cocycle F de P le long de la paire de blocs (A en tête, B en queue, transformés par le passage Y → Y + 28) s'annule exactement.

## 4. Vers « 0 ∉ L » (conjecture, sans preuve)

- Aucune obstruction locale n'est trouvée : ni mod 7, ni mod 16, ni par une forme binaire (voir §2).
- **Stratégie proposée : descente le long des familles du §3.**
  - (i) Démontrer la neutralité des blocs (identité de cocycle finie).
  - (ii) Réduire tout couple à un « cœur » sans paire pompable.
  - (iii) Montrer que |d₂| croît avec la taille du cœur. Alors {|k| < K} ne fait intervenir qu'un nombre fini de cœurs, et 0 ∉ L devient une vérification finie sur ces cœurs.
- Test de cohérence : dans les classes fertiles, les zéros s'organisent en familles de même nature (§3). La stratégie ne prouve donc rien de faux. Elle est spécifique à la classe par ses blocs neutres.
- Les étapes (ii) et (iii) ne sont ni faites ni testées : c'est une **conjecture**.

## Résumé (10 lignes)

1. (Calculé) Niveaux des jumelles (n ≤ 10¹¹) : 7, 20, 34, 48, 50, 57, 63, 98, 99, 105, … ; ils sont épars (34 ≤ 400), chacun atteint de 2 à 67 fois, et 0 n'en fait jamais partie.
2. (Calculé) Les classes fertiles ont des ensembles de niveaux **différents**, et pas seulement « jumelles ∪ {0} » : par exemple 0, 2, 9, 16, … pour (1,4,8,3,5) et 0, 28, 48, 70, … pour (2,2,5,5,5).
3. (Calculé) k mod 7 est une fonction de n mod 7, avec la même table pour les jumelles et (2,2,5,5,5) (même m, t). k mod 4 est une fonction de n mod 16, avec une table qui dépend de la classe.
4. (Calculé, négatif) Ces lois permettent k = 0 : il faut n ≡ 2, 5 (mod 7) et n ≡ ±7 (mod 16), et les niveaux 168 et 252, multiples de 28, existent. Aucune forme binaire de discriminant |Δ| ≤ 3000, ni D, ne représente tous les niveaux.
5. (Calculé) Les petits niveaux viennent de couples où cf(Y/n) et cf((Y+28)/n) ne diffèrent que par des réécritures locales universelles, avec des quotients partiels petits.
6. (Calculé) Le niveau est une fonction (non additive) de la tête et de la queue de cf(Y/n) : 4 554 couples (tête, queue), dont 2 ambigus.
7. (Calculé) Récurrence : les familles de pompage H·A^(j+1)·C·B^j·T, avec A = (1,1,10,1) et B = (10,1,1,1), restent dans la classe avec un d₂ exactement constant (niveaux 34, 7 et −841, jusqu'à n ~ 10²⁶).
8. (Calculé) Les 1 177 insertions de ce type qui restent dans la classe ont toutes le même niveau. Des familles analogues, à blocs propres à chaque classe, existent partout, y compris pour le niveau 0 des classes fertiles.
9. (Conjecture) Chaque niveau est une réunion de familles de pompage (le milieu est neutre). L'invariance pour tout j reste à démontrer par une identité finie du cocycle F.
10. (Conjecture) Preuve possible de 0 ∉ L par descente : on réduit à des « cœurs », puis on montre que |d₂| croît avec la taille du cœur, ce qui laisse une vérification finie. Aucune obstruction locale (mod 7, mod 16, forme binaire) n'existe.

Fichiers : `levels.py`, `ratios.py`, `resid.py`, `func.py`, `func2.py`, `law2.py`, `law7.py`, `qftest.py`, `cf.py`, `cfstat.py`, `windows.py`, `heads.py`, `additive.py`, `pump.py`, `pump2.py`–`pump5.py`, `pump4b.py`, `famfind.py`, `cusp.py`.
- `cusp.py` est un essai de loi parabolique pour des pointes non admissibles. Il est non concluant : les signes de d₂ ne sont pas normalisés.
- `pump2.py`, `pump3.py` et `pump5.py` sont des essais d'insertion trop restrictifs : `pump3.py` avait une erreur d'indice, et les deux autres ont donné 2 succès puis 0. Ils ne servent pas aux résultats.
