# Test of a Vieta-type descent (main session)

Idea: by the parabolic law of agent O, k ↦ *d*<sub>2</sub>(*P*<sup>*k*</sup>*c*) is a parabola. A hypothetical zero *c*\* would then have a second zero on each such parabola, as in Vieta jumping (Markov numbers). If one could always jump to a zero of smaller height, every zero would descend into the region already searched, which has none: a proof by descent.

Results (**computed**):

- `vieta_lines.py` (output `vieta_lines.txt`), twins: along the line *f* + *s f*<sub>0</sub>, *d*<sub>2</sub> is a quadratic polynomial in *s* when *s* runs over the multiples of *t* = det(*f*, *f*<sub>0</sub>) (60 lines out of 60), but **not** when *s* runs over all integers (0 out of 60). So the parabola only exists along the powers of *P*, and the second root is a point of the line only when *t* divides β.
- `vieta_test.py` (output `vieta_test.txt`), three fertile classes: the point *f* − β*f*<sub>0</sub> is often again a zero of smaller height (20 out of 25 orbits of zeros for (1,3,8,3,6), 7 out of 10 for (2,2,5,5,5), 0 out of 3 for (1,4,8,3,5)), but always with *t* not dividing β, so not by a power of *P*: the law does not explain these jumps. And several zeros of each class do not descend at all (with *c*<sub>0</sub> of denominator below 80).

Conclusion: **negative for now.** The zeros of the fertile classes do not form a single tree reached by these jumps, and the law gives no jump that is guaranteed. A descent would need another move, still to be found.
