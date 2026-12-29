#!/bin/bash
# compare enum (mode dump) avec ref_enum.py (methode brute de F) pour n<=200000, m=28
for w in 1,9,11,2,2 1,2,2,11,9 2,2,5,5,5 1,4,8,3,5 1,1,1,2,1,2,1,2,6 1,27,27; do
  args=$(python3 -c "
from s2classes import setupword
s=setupword(tuple(int(a) for a in '$w'.split(',')))
A,B,C=s['form']; print(A,B,C,s['g'],s['tu'],s['uu'],200000,s['m'],s['t'])")
  ww=$(echo $w | tr , -)
  ./enum $args 1 > val_$ww.txt
  if diff <(grep '^P' val_$ww.txt | awk '{print $2,$3}' | sort) <(sort ref_${ww}_200000.txt) >/dev/null; then st=IDENTIQUE; else st=DIFFERENT; fi
  echo "$w : $(grep -c '^P' val_$ww.txt) couples, ref $(wc -l < ref_${ww}_200000.txt), $st ; zeros: $(grep ZERO val_$ww.txt | tr '\n' ' ')"
done
