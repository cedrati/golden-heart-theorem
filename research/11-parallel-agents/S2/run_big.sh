#!/bin/bash
# usage: run_big.sh mot N  -> big_<mot>_<N>.out (+ small_, samp_)
w=$1; N=$2; ww=$(echo $w | tr , -)
args=$(python3 -c "
from s2classes import setupword
s=setupword(tuple(int(a) for a in '$w'.split(',')))
A,B,C=s['form']; print(A,B,C,s['g'],s['tu'],s['uu'],$N,s['m'],s['t'])")
echo "# enum $args" > big_${ww}_$N.out
( time S2SMALL=small_${ww}_$N.txt S2SAMPLE=samp_${ww}_$N.txt S2RATE=100000 ./enum $args 0 ) >> big_${ww}_$N.out 2>&1
