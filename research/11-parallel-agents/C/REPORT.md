# Piste C : comment D_c(u) dépend de la fraction continue de c — rapport

Agent C. Tout est dans /tmp/agents/C. Rien n'a été modifié dans /home/claude/golden-heart-theorem et aucun commit n'a été fait.
Étiquettes utilisées : **PROUVÉ** (argument écrit ici, court et complet), **CALCULÉ** (vérifié par programme, dans les bornes indiquées), **CONJECTURE**. Je ne prétends à aucune nouveauté.

## 0. Conclusion en bref

**Je n'ai trouvé aucune obstruction pour les jumelles.** Les deux classes restent ouvertes.

En chemin, quatre résultats utiles et un calibrage :

1. Le premier coefficient non trivial de D_c en u = 1 est un entier d₂(c), avec une formule explicite via un cocycle (§2, PROUVÉ et CALCULÉ). Il détecte les coïncidences presque parfaitement. Sur les 164 classes fertiles, N ≤ 80 : 34 262 zéros de d₂, et **tous** sont de vraies coïncidences (D_c ≡ 0). Sur 327 classes stériles (écarts 3 à 22, N ≤ 60), **un seul** faux positif. Pour les jumelles : **aucun zéro de d₂ jusqu'à N = 1000** (43 578 fractions admissibles), et min |d₂| = 1680 = 7·240.
2. Une explication : la **positivité**. W_c = D_c / ((u²−1)²(u²+1)) a presque toujours tous ses coefficients du même signe (environ 99 % des c, §3). Dans ce cas W_c(1) = ±Σ|coef|, donc D_c = 0 ⇔ d₂(c) = 0 (PROUVÉ). Le faux positif stérile est justement un c où la positivité est en défaut.
   - Conséquence pour les jumelles : il suffirait de montrer que **d₂(c) ≠ 0 pour toutes les c admissibles**, un problème diophantien sur un seul entier. Je n'ai pas su le faire.
3. Pistes testées qui ne séparent rien (NÉGATIF) : congruences sur d₂, coefficients extrêmes, polygone de Newton et profondeur u-adique, valeurs en u = ±1 et u = ±i, forme hermitienne invariante, hauteur archimédienne sur le corps de la moitié (§4).
4. Familles « semi-convergents » et « préfixe du point fixe + quelques chiffres » :
   - elles contiennent le bon c pour 157 des 166 classes fertiles ;
   - pour les jumelles, rien dans ces familles, jusqu'à des dénominateurs bien au-delà de 10⁵. C'est une exclusion **rigoureuse** des c testés (D ≢ 0 modulo p), mais ce n'est pas une preuve pour la classe.
   - Fait structurel : **aucun semi-convergent des points fixes n'est admissible pour les jumelles**, pour une raison 2-adique. Mais 18 classes fertiles partagent ce trait, donc ce n'est pas une obstruction (§5).

## 1. Mise en place (CALCULÉ)

- `lib.py` réimplémente ρ, M = ρ(h)K₀ − I, v_c, c' = Rc et D_c en polynômes de Laurent exacts (python-flint).
- Vérifications faites :
  - ρ respecte les relations (ρ(ST)³ = −I, multiplicativité sur des exemples) ;
  - pour 164 des 166 classes fertiles, la fraction donnée par `/tmp/adn/s3` (N ≤ 400) donne bien D_c ≡ 0 ;
  - les deux classes restantes ont besoin d'une autre rotation : (1,6,1,7,6), N = 641, et (1,1,2,3,4,1,5), N = 1594. Le minimum sur les rotations est alors petit : N = 11 et N = 116.
- Le passage en q = u² (`qlev.py`) passe par la conjugaison par diag(1,u). Avec elle, M et v_c deviennent des polynômes en q.

## 2. Le jet d'ordre 2 en u = 1

### Fait 1 (PROUVÉ)
Posons u = eˢ. La déformation d'ordre 1 de ρ est un **cobord** : ρ'(g) = gS − Sg.
- Il suffit de le vérifier sur les générateurs : ρ'(S) = 0 et ρ'(T) = H = diag(1,−1) = −[S,T].
- Conjuguons par e^{sS} : ρ̃(g) = e^{sS}ρ(g)e^{−sS} = g + s²·y(g) + O(s³).
- y est un 1-cocycle (y(g₁g₂) = y(g₁)g₂ + g₁y(g₂)), avec y(S) = 0 et y(T) = (1/2, 1; 1, 1/2).
- De plus K̃₀ = e^{sS}K₀e^{−sS} = (1+2s²)·W + O(s³).
- Y(g) = y(g)g⁻¹ n'est pas un cobord : un cobord nul sur S est de la forme βS, et Y(T) n'est pas multiple de TST⁻¹ − S. C'est donc une classe non nulle de H¹(SL₂(ℤ), sl₂(ℚ)). Par Eichler–Shimura (poids 4, sans forme parabolique), cet espace est de dimension 1 : c'est la classe d'Eisenstein (classique).

### Fait 2 (PROUVÉ)
Le terme d'ordre 1 de D_c est identiquement nul, donc D_c s'annule à l'ordre ≥ 2 en u = 1.
- Le terme d'ordre 1 vaut det(A·f₂, f') + m, avec A = E − I, f = g·e₁, f₂ = g·e₂, f' = A f/m.
- Or det(A f₂, f') = det(A f₂, A f)/m = −m.

### Formule de d₂ (dérivation écrite, puis CALCULÉ)
On note g' la matrice de colonne f', et α = det(A f₂, g'e₂).

d₂(c) = α + det(A·y(g)e₁, f') + m·det(f', y(g')e₁) + det(y(h)W f, f') + 2·det(f, f').

- Le résultat ne dépend pas des choix g → gT et g' → g'T (vérifié à la main).
- Il coïncide avec le calcul direct par jets (`jet2.py`, `d2formula.py`) au signe près, et ce signe vient seulement de la normalisation de c'.
- d₂ est donc un entier calculable en O(longueur des fractions continues de c et c').

### Statistiques de d₂ (CALCULÉ)

**Jumelles :**
- pgcd des valeurs = 240 ;
- aucun zéro pour N ≤ 1000, e ∈ [−4N, 4N] (43 578 c admissibles), pour (1,9,11,2,2) ; aucun non plus pour (1,2,2,11,9) avec N ≤ 400 ;
- aucune congruence n'interdit 0 : pour tout module n < 3000, on trouve des c avec d₂/240 ≡ 0 (mod n) ;
- les petites valeurs de |d₂|/240 sont rares et forment le même ensemble pour les deux jumelles : 7, 20, 34, 48, 57, 98, 99, 146, 153, 154, … (nombreuses paires n, n+1) ;
- aucune forme quadratique binaire de discriminant non carré n'explique cet ensemble (test de discriminants |Δ| ≤ 3000).

**Comportement global :** d₂(c) ≈ N²·F(e/N), avec F irrégulière. Les petites valeurs se regroupent près de quelques points : vers −0,405 (R⁻¹∞ = −15/37), vers 1,096 et 1,121 (de part et d'autre de ξ₊ ≈ 1,1100), vers −0,238 et −0,189 (`signch.py`).

**Comparaison entre classes, N ≤ 250 (`d2count.py`) :**

| Classes | Avec au moins un zéro de d₂ | Zéros pour 1000 c admissibles |
| --- | --- | --- |
| Fertiles (écarts 24 à 31) | 62 sur 65 | médiane 2,5 |
| Stériles « ideal » | 0 sur 16 | 0 |
| Stériles « negative t » (échantillon) | 0 sur 25 | 0 |
| Jumelles | 0 sur 2 | 0 |

**d₂ = 0 contre D = 0 :**
- fertiles, N ≤ 80 : 34 262 zéros de d₂, tous des coïncidences ;
- stériles, écarts 3 à 22, N ≤ 60 : 1 faux positif sur 327 classes, à savoir c = −31/56 dans 20 (1,1,4,1,2,3,3) ;
- le signe de d₂ (normalisation canonique) n'est défini pour aucun type de classe.

## 3. Positivité (CALCULÉ, puis CONJECTURE)

- Divisibilité : pour les jumelles et pour beaucoup de classes, D_c est divisible par (u²−1)²(u²+1). On a D(±1) = 0 à l'ordre 2 et D(±i) = 0 pour les 625 c testés des jumelles. Ce n'est pas vrai pour toutes les classes : dans certaines classes stériles, D_c n'est pas divisible par ce produit.
- Signe des coefficients du quotient W_c :
  - fertiles, N ≤ 50 : 40 612 c de signe constant, 482 c « mixtes » (environ 1 %), réparties dans 113 classes ;
  - jumelles, N ≤ 120 : 622 de signe constant, 3 mixtes ((33,95), (51,101), (−99,107)).
  - Les c mixtes ont souvent un grand dernier quotient partiel ([−1,42], [2,46], …).
- **PROUVÉ (trivial) :** si W_c est de signe constant, alors d₂(c) = ±8·W_c(1) = ±8·Σ|coef|. Donc D_c = 0 ⇔ d₂(c) = 0, et |d₂| ≥ 8·(nombre de coefficients non nuls). Cela explique les 34 262 sur 34 262. Le seul faux positif stérile (c = −31/56) est un cas mixte.
- **Ce qui reste :** dans tous les cas, D_c = 0 ⇒ d₂(c) = 0. Une preuve que **d₂(c) ≠ 0 pour toute c admissible** fermerait donc les jumelles, positivité ou non. C'est la piste qui me paraît la plus prometteuse : un entier avec une formule via le cocycle d'Eisenstein de poids 4, donc des sommes de type Dedekind–Rademacher. Je ne l'ai pas menée à bout.

## 4. Pistes qui ne séparent rien (NÉGATIF)

- **Coefficients extrêmes et polygone de Newton :**
  - le coefficient dominant de D_c vaut presque toujours ±1, y compris dans les classes fertiles ;
  - la profondeur d'annulation aux deux bouts, v_u(det) − v_u(Mv) − v_u(v'), est la même en bas et en haut ; elle vaut au moins 17 pour les jumelles et n'est pas bornée (57 en c = 127/117) ;
  - elle tend vers l'infini quand c → ξ₊, parce que les q-déformations convergent u-adiquement vers la droite propre de ρ(h)K₀, que M fixe. Aucune borne n'est donc possible.
- **Condition d'écart des degrés :** une coïncidence impose span(Mv_c) − span(v_{c'}) = 26. Cette condition est souvent satisfaite (10 c pour N ≤ 60), donc elle ne filtre rien.
- **Forme hermitienne invariante :**
  - ρ préserve J = (−δ², −δ; δ, −δ²) (PROUVÉ sur T et S), qui est défini positif sur l'arc |sin θ| > 1/2 de |u| = 1 ;
  - M est J-conforme : M*JM = det(M)·J. C'est CALCULÉ (v_c*(M*JM − det M·J)v_c ≡ 0 pour toutes les c testées de 6 classes), pas démontré en général ;
  - la condition de norme qu'on en tire est donc vide ;
  - sur cet arc, l'image de ρ est dense (non discrète) hors des racines de l'unité d'ordre ≤ 5, où elle est finie (déjà testé par `obs.py`).
- **Hauteur archimédienne :**
  - si x est la moitié qui tue Mv_c et q₀ une racine de x, une coïncidence impose v_c(q₀) = unité × k₀, avec k₀ générateur unimodulaire du noyau (le groupe de classes est trivial). D'où H(c) := ∏_σ ‖v_c(σq₀)‖ = H₀ (PROUVÉ) ;
  - vérifié sur 3 classes fertiles : égalité exacte avec la bonne moitié (CALCULÉ) ;
  - mais H n'est pas monotone : min H(c) reste sous H₀ à toutes les échelles testées (N jusqu'à 1000). La finitude abstraite (réseau O_L² modulo les unités) n'est pas exploitable.
- **Congruences :** aucune pour d₂ (voir §2). Les tests de jets modulo N des autres agents passaient déjà.

## 5. Familles structurées de candidats

- **Pour les classes fertiles,** le bon c' est très souvent un semi-convergent de ξ₊ = [w̄], le point fixe attractif de E, commun à R :
  - 107 sur 164 à la rotation 0 ;
  - un zéro dans les semi-convergents de ξ± pour 124 classes sur 164.
- **Jumelles :** aucun semi-convergent de ξ±, ni comme c ni comme c', n'est admissible, et cela pour les 10 rotations (des deux mots). Raison 2-adique à la rotation 0 :
  - on a A ≡ (0,0; 2,6) mod 8 ;
  - l'admissibilité exige e, N impairs et e − N ≡ 2 (mod 4) ;
  - les semi-convergents qui passent le test modulo 28 ont e ≡ N (mod 4), donc pgcd = 2m.
  - Ce n'est pas une obstruction : 18 classes fertiles n'ont, elles non plus, aucun semi-convergent admissible (`semicount.py`).
- **Famille F(K, B)** = préfixe du développement de ξ±, dernier chiffre abaissé, puis au plus K chiffres ≤ B (`fam.py`, test modulo p = 2⁶¹−1 en deux points) :
  - avec K = 2, B = 8, sur 2 périodes, elle contient une coïncidence pour 157 des 166 classes fertiles ;
  - les 9 manquées sont les classes à « départ lointain » (écarts 15, 18, 24, 31) ; K = 3, B = 6 en récupère 3.
- **Jumelles, toutes rotations (10 mots) :**
  - K = 2, B = 15, profondeur 40 : environ 3 100 c admissibles par rotation ;
  - K = 3, B = 7, profondeur 20 : environ 2 100 c admissibles par rotation ;
  - **aucun zéro**. Comme D_c ≢ 0 mod p en un point, D_c ≠ 0 pour ces c : c'est une exclusion rigoureuse, avec des dénominateurs jusqu'à environ 10²⁰. Il n'y a pas de conclusion pour la classe : la famille n'est pas complète (elle manque 9 classes fertiles, auxquelles les jumelles ressemblent).

## 6. Fichiers (/tmp/agents/C)

| Fichier | Rôle |
| --- | --- |
| `lib.py` | ρ, M, v_c, D_c exacts |
| `qlev.py` | passage en q |
| `fert.pkl` | bons c des fertiles |
| `jet2.py`, `scan2.py` | d₂ par jets |
| `d2formula.py` | formule de d₂ via le cocycle |
| `vals.py`, `modn.py`, `qf.py`, `signch.py`, `smalld2.py`, `d2count.py`, `d2sign.py`, `d2vsD.py`, `d2vsDall.py`, `falsepos.py` | statistiques de d₂ |
| `pos.py`, `pos2.py`, `posfert.py` | positivité |
| `delta.py`, `ex2.py`, `ldepth.py`, `lead.py` | degrés, profondeurs, coefficients dominants |
| `herm.py` | forme J |
| `height.py`, `tree.py`, `t5.py` | hauteur |
| `semi2.py`, `semitest.py`, `semicount.py`, `diag.py`, `farstart.py`, `fam.py`, `famtest.py`, `fam9.py`, `famtwins.py` | familles de candidats |
| `famall.txt`, `famtwins3.txt` | sorties des recherches par familles |
