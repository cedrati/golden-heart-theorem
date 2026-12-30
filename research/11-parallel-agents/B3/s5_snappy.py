"""Task 2/3: closures of the class braids beta_w (lift of E^2) in SnapPy: volume, symmetry group, amphicheirality.
Numerical (SnapPy, hyperbolic structures); symmetry groups are certified only if SnapPy says so."""
import warnings; warnings.filterwarnings('ignore')
import snappy
from b3lib import class_braid, h_braid
from s2_classes import CL
out = []
for k, w in CL.items():
    bw = class_braid(w)
    Lk = snappy.Link(braid_closure=bw); Lk.simplify('global')
    M = Lk.exterior()
    vol = M.volume(); sol = M.solution_type()
    try:
        G = M.symmetry_group(); g = (G.order(), str(G), G.is_amphicheiral(), G.is_invertible_knot() if M.num_cusps()==1 else '-')
    except Exception as e: g = ('?', repr(e)[:60], '?', '?')
    hom = M.homology()
    out.append(f'{k:10s} {str(w):28s} cusps={M.num_cusps()} crossings(simplified)={len(Lk.crossings)} vol={float(vol):.6f} {sol}  H1={hom}  sym order={g[0]} ({g[1]}) amphicheiral={g[2]}')
    print(out[-1], flush=True)
open('s5_snappy.txt', 'w').write('\n'.join(out) + '\n')
