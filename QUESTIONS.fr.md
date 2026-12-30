<p align="center"><b><a href="README.fr.md">Accueil</a></b> · <b><a href="THEOREM.fr.md">Le théorème</a></b> · <b><a href="QUESTIONS.md">English</a></b></p>

# Les questions derrière les jumelles

Tout ce qui est sur cette page est une **question** ou une **interprétation**, pas un résultat. Les résultats, chacun avec son statut, sont dans le [README](README.fr.md#6-la-question-ouverte--les-jumelles) et aux [§9 et §10 du théorème](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit).

## 0. La question centrale

> **Existe-t-il un élément γ du groupe Γ′ tel que C̃<sub>γ</sub>(f<sub>1</sub>) = −d<sub>2</sub>(f<sub>1</sub>) ?**

Ici Γ′ est le groupe qui conserve les points admissibles, C̃ est le cocycle d'Eisenstein qui dit comment <i>d</i><sub>2</sub> change le long de Γ′, et f<sub>1</sub> = (−5, 17) est un point de la seule orbite où un zéro reste possible ([agent MF](research/11-parallel-agents/README.md#agent-mf-eisenstein-or-cusp-forms-purely-eisenstein), **preuve écrite**).

- Si la réponse est **non**, les deux classes jumelles sont stériles.
- Si la réponse est **oui**, on obtient un candidat, un point où <i>d</i><sub>2</sub> = 0, qu'il faudra encore examiner à tous les ordres.

**Le programme de recherche :** déterminer l'image du cocycle sur l'orbite admissible, **au-delà des congruences** (taille, signe, structure), et prouver que la valeur interdite n'en fait pas partie. Les congruences seules ne suffiront pas : sur les 22 modules testés, aucun n'exclut la valeur interdite (**calculé**, [agent QC2](research/11-parallel-agents/README.md#agent-qc2-qc-finished-no-local-obstruction-the-number-240-is-not-forced)). Tout le reste de cette page (Farey, modulo 7, Eisenstein, géométrie de Fricke, physique) est un outil au service de cette question.

## 1. La question mathématique

Parmi les 1 309 classes de coïncidences avec <i>a</i> − <i>b</i> de 1 à 34, deux ne sont pas tranchées : les jumelles (1,9,11,2,2) et (1,2,2,11,9). Une coïncidence exige qu'un entier <i>d</i><sub>2</sub>(<i>c</i>) s'annule.

> **Question 1.** Pour la classe (1,9,11,2,2), a-t-on <i>d</i><sub>2</sub>(<i>c</i>) ≠ 0 pour tout <i>c</i> admissible ? Par exemple, a-t-on toujours |<i>d</i><sub>2</sub>(<i>c</i>)| ≥ 1680 ?

Ce qu'on sait : aucun zéro jusqu'à 10<sup>11</sup> (**calculé**) ; un zéro n'est possible que si <i>n</i> ≡ ±2 (mod 7) (**Lean**) ; la question se ramène à une seule orbite et une seule équation (**preuve écrite**).

## 2. Pourquoi les outils habituels ne suffisent pas

Les jumelles passent tous les tests locaux : modulo 2, modulo 7, les groupes de classes. Ces tests donnent la même réponse pour les jumelles que pour certaines classes fertiles (**preuve écrite**). La structure modulaire de <i>d</i><sub>2</sub> est elle aussi la même que dans des classes fertiles, qui ont bien des zéros (**calculé**).

> **Question 2.** Qu'est-ce qui sépare les jumelles de la classe fertile (1,1,1,2,1,2,1,2,6), qui a le même <i>m</i> = 28, le même ordre et le même genre, et qui a pourtant des zéros ?

La seule différence trouvée jusqu'ici est une forme quadratique propre à chaque classe. Un agent compare ces formes en ce moment.

## 3. Trois questions sur la question

**Une obstruction globale cachée ?** En géométrie arithmétique, une équation peut avoir des solutions modulo tout nombre et n'en avoir aucune : le principe local-global échoue. La raison est parfois un invariant caché qui ne voit que l'objet entier, comme l'obstruction de Brauer–Manin (Manin, 1970). Les jumelles ressemblent à cela : rien de local ne les exclut.

> **Question 3.** Existe-t-il un invariant global, calculable pour chaque classe, nul pour les classes fertiles et non nul pour les jumelles ? Un tel invariant serait un objet nouveau, pas seulement une preuve.

**Vrai par structure, ou vrai par hasard ?** Certains énoncés sont vrais sans raison profonde, comme une suite de chiffres qui n'apparaît pas dans le premier milliard de décimales de π. On ne peut les prouver qu'en vérifiant, ce qui est impossible ici, car la recherche est infinie. Nos données penchent vers la structure : dans toutes les classes fertiles testées, chaque zéro de <i>d</i><sub>2</sub> trouvé était une vraie coïncidence, avec une symétrie de plus, jamais un accident (**calculé**). Mais une heuristique qui traite <i>d</i><sub>2</sub> comme aléatoire ne peut pas non plus exclure un zéro tardif (**calculé**, agent HE).

> **Question 4.** La stérilité des jumelles est-elle un fait rigide, avec une raison, ou un fait vrai par hasard ?

**Pourrait-elle être indémontrable ?** En général, aucun algorithme ne décide si une équation en nombres entiers a une solution (Matiyasevich, 1970). Pour notre question, il y a un point subtil. Si une coïncidence existait, on pourrait la trouver et la vérifier. Donc si la question était indémontrable, il n'y aurait pas de coïncidence : les jumelles seraient stériles, sans preuve. C'est logiquement possible, mais très rare pour un énoncé aussi concret, et nous ne nous y attendons pas.

> **Question 5.** La question 1 est-elle décidable en pratique, par un argument fini ?

## 4. Ce que la physique pourrait apporter

Les objets de ce travail vivent aussi en physique. Ce sont des faits connus, pas nos résultats :

- Le polynôme de Jones sort d'une théorie quantique des champs, la théorie de Chern–Simons, où un nœud est la trajectoire d'une particule (Witten, 1989).
- La gravité en 2+1 dimensions s'écrit aussi comme une théorie de Chern–Simons (Witten, 1988). Le même langage décrit donc les nœuds et un modèle simple de la gravité.
- Les espaces lenticulaires <i>L</i>(<i>n</i>,<i>a</i>), qui apparaissent dans nos sommes, sont des espaces où ces invariants quantiques se calculent exactement (Jeffrey, 1992).
- Les formes modulaires quantiques, ce que <i>d</i><sub>2</sub> s'avère être (**calculé numériquement**, agent MU), ont été introduites à partir des invariants quantiques des espaces de dimension 3 (Zagier, 2010).
- Les états de certains trous noirs ont été comptés avec des sommes sur les fractions de Farey (« A Black Hole Farey Tail », Dijkgraaf, Maldacena, Moore et Verlinde, 2000) : le même pavage de Farey que sur notre figure des jumelles.

La tension entre local et global a aussi une image physique : des lois locales en chaque point, et une forme globale de l'espace que les lois locales ne voient pas. Dans notre problème, les tests locaux ne voient rien, et la réponse est peut-être dans la géométrie globale de la surface <i>X</i><sub>0</sub>(28), ses pointes et sa boucle fermée (**interprétation**).

**Orbites fermées et symétrie cachée** (**interprétation**). Une orbite classique dans un potentiel en 1/r, celle d'une planète ou d'un électron classique, se referme grâce à une symétrie cachée (le vecteur de Runge–Lenz). Dans notre problème, chaque zéro trouvé dans une classe fertile vient avec une symétrie de plus : <i>M</i> entrelace deux matrices paraboliques (**preuve écrite** qu'un sol équivaut à cela, agent Z). Les jumelles semblent n'avoir aucune symétrie de plus : les seules matrices qui commutent avec <i>E</i> sont les ±<i>E</i><sup><i>k</i></sup> (**preuve écrite**). Dans cette image, elles seraient une orbite qui ne se referme jamais. Deux autres analogies : <i>d</i><sub>2</sub> ne prend que des valeurs sur des niveaux discrets, avec un écart entre 0 et 1680, comme des niveaux d'énergie ; et la loi modulo 7 interdit un zéro sauf si <i>n</i> ≡ ±2 (mod 7), comme une règle de sélection.

**Un pont entre orbites fermées et spectres.** La formule des traces de Selberg (1956) relie les longueurs des géodésiques fermées d'une surface, comme la boucle de longueur environ 13,3 que l'axe des jumelles dessine sur <i>X</i><sub>0</sub>(28), au spectre de cette surface. Son équivalent en physique est la formule des traces de Gutzwiller (1971), qui relie les orbites périodiques classiques d'un système à ses niveaux d'énergie quantiques. Nos objets (géodésiques fermées, séries d'Eisenstein, opérateurs de Hecke de valeurs propres 1 + <i>p</i><sup>3</sup>) vivent dans ce cadre. Une telle formule pourrait aider à contrôler la taille de <i>d</i><sub>2</sub> le long de l'orbite ; cela n'a pas été essayé.

**Géodésiques et trous noirs jouets** (**interprétation**). En relativité générale, un corps en chute libre suit une géodésique. La boucle des jumelles est une géodésique fermée d'une surface de courbure négative constante : c'est l'orbite d'une particule libre dans un petit univers courbé à deux dimensions. En gravité à 2+1 dimensions, il existe des trous noirs, découverts par Bañados, Teitelboim et Zanelli (1992), que l'on construit en repliant l'espace anti-de Sitter avec une seule matrice hyperbolique ; la circonférence de l'horizon est la longueur de translation de cette matrice. Avec <i>E</i><sup>2</sup> (qui préserve l'orientation ; <i>E</i> elle-même est de déterminant −1), cette longueur vaut environ 26,66, proche de 8 log 28 (**calculé**). Mais toutes les classes de <i>m</i> = 28, fertiles ou non, donnent la même longueur : la géométrie de la boucle ne voit pas ce qui distingue les jumelles, et rien dans la physique de ces trous noirs ne correspond aujourd'hui aux zéros de <i>d</i><sub>2</sub>.

> **Question 7.** Des outils venus de la physique, comme les sommes de Farey, l'holographie ou le comptage d'états, peuvent-ils aider pour la question 1 ? Rien n'indique que les jumelles nous apprennent quelque chose sur la gravité quantique : le langage commun est une source d'outils, pas une découverte physique.

## 5. Une question sur la méthode

Ce travail a été fait par une personne et des IA. Chaque résultat est marqué comme vérifié par Lean, prouvé par écrit, calculé ou conjecturé, et les résultats négatifs sont gardés.

> **Question 6.** Ce genre de collaboration peut-il produire des résultats qui tiennent face à une relecture humaine ? **Aucun humain n'a encore relu ce travail.** Les remarques sont bienvenues dans une issue.

## Pour aller plus loin

- [Les jumelles dans le README](README.fr.md#6-la-question-ouverte--les-jumelles) : une explication courte, avec des figures.
- [La synthèse](THEOREM.fr.md#10-synthèse-et-ce-quon-en-déduit) : les résultats et ce qu'on en déduit.
- [Les notes des agents](research/11-parallel-agents/README.md) : toutes les pistes, y compris celles qui ont échoué.
