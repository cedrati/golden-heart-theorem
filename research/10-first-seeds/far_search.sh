#!/bin/sh
# Search a starting point for the open class (1,9,11,2,2) of a-b = 28, with denominators from 20,000 to 100,000.
# Each line of data/twin_rotations.txt is: rotation, a-b, and the matrix E of one rotation of the word.
# Output, one line per rotation: rotation, e, N (N = -1: nothing found), number of candidates tested.
# About 10 minutes per rotation on one core.
cd "$(dirname "$0")"
gcc -O3 -o s3 s3.c
while read -r line; do echo "$line" | ./s3 100000 20000; done < data/twin_rotations.txt
