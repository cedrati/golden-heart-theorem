"""Step 2: write PREDICTIONS.md from p1_classes.tsv, BEFORE any coincidence search on m >= 35. Prints its sha256."""
import os, hashlib, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'p1_classes.tsv')) if not l.startswith('#')]
ms = sorted(set(int(r[0]) for r in rows))
surv = [r for r in rows if r[4] == 'OUI' and r[3] == '1']
L = ['# PREDICTIONS (pré-enregistrées, a − b = %d à %d) — ne pas modifier' % (ms[0], ms[-1]), '',
     'Écrit par `p2_write_predictions.py` à partir de `p1_classes.tsv`, **avant toute recherche de coïncidence** pour ces valeurs de m.', '',
     'Classes énumérées : %d. Exclues : %d (somme paire : %d ; 1re condition : %d ; 2e condition : %d). Survivantes (les deux conditions, somme impaire) : %d.' % (
        len(rows), len(rows) - len(surv), sum(1 for r in rows if r[3] == '0'), sum(1 for r in rows if r[4] == 'pas norme'),
        sum(1 for r in rows if r[4] == 'ideal non'), len(surv)), '',
     'Règles de prédiction :',
     '- **H1 (C1 ⇒ stérile)** : si C1 est vrai, la classe est prédite **stérile** (aucune coïncidence). Une telle classe trouvée fertile falsifie C1.',
     '- **H2 (critère complet)** : les deux conditions + somme impaire + C1 faux ⇒ prédite **fertile**. (Hypothèse plus forte : « C1 est la troisième condition manquante ».)',
     '- C2 (énergie paire/impaire, TP) : **non calculé** (pas bon marché : il demande les orbites de d₂ jusqu\'à |n| ≈ 10⁸ pour chaque classe).',
     '- Rappel : les classes exclues (conditions, parité) sont stériles par théorèmes Lean ; elles ne sont pas des prédictions.', '',
     'Pour information, C1 vrai parmi toutes les classes énumérées (exclues comprises) : %d.' % sum(1 for r in rows if r[5] == '1'), '',
     '| m | mot | E (une représentante) | Φₙ(u)^e dans Θ | deg reste | C1 | prédiction |', '| --- | --- | --- | --- | --- | --- | --- |']
for r in surv:
    L.append('| %s | (%s) | %s | %s | %s | %s | %s |' % (r[0], r[1].replace(' ', ','), r[2], r[6], r[7], 'vrai' if r[5] == '1' else 'faux',
             '**stérile** (H1)' if r[5] == '1' else 'fertile (H2)'))
txt = '\n'.join(L) + '\n'
p = os.path.join(HERE, 'PREDICTIONS.md')
if os.path.exists(p): sys.exit('PREDICTIONS.md exists: refusing to overwrite')
open(p, 'w').write(txt); print(hashlib.sha256(txt.encode()).hexdigest(), len(surv), 'survivors')
