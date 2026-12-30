"""AR5a : les zeros des classes fertiles (boite ar3) vus comme membres de familles [w ; t, tail]."""
import json
from ar5lib import *
for name in ('witness', 'cousin'):
    w0, V, Q = CLASSES[name]
    Z = json.load(open('ar3_%s_1500_30.json' % name))
    print('==', name, w0, ':', len(Z), 'zeros dans la boite Y <= 1500')
    for v, z, Y in Z:
        fc = cf(z, Y)
        line = []
        for i in range(1, len(fc)):          # position libre i
            w, t, tail = fc[:i], fc[i], fc[i+1:]
            for t0, c, zs in fam(Q, w, tail):
                if (t - t0) % 14 == 0:
                    tag = 'NUL' if zs == 'IDENTIQUEMENT NUL' else ('deg%d' % max(k for k in range(4) if c[k] != 0))
                    line.append('%d:%s' % (i, tag))
        print('  %-40s x=%9.5f  positions libres -> %s' % (fc, z/Y, ' '.join(line)))
