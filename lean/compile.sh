#!/usr/bin/env bash
# Compiles the 46 files one by one, from an empty folder, as for compilation.log.
# Needs Lean 4.37.0 (see lean-toolchain) and a built Mathlib at commit
# b19a33db3379b26e9dd8e640ee93c4f0548fca0a on LEAN_PATH.
# Usage: cd lean && LEAN_PATH=/path/to/mathlib/oleans:... bash compile.sh
# The simpler way is: lake exe cache get && lake build
set -u
D=$(mktemp -d); export LEAN_PATH="${LEAN_PATH:-}:$D"
F1="Parity Obstruction Orientations Criterion Pair943 Counterexample Paper NoteA Doree Twisted Presentation Golden F3 Mech Congruence Heart HeartExtras GoldenAll Seed LambdaCriterion Census Germination Palindrome Seeds Sterile Converse Knots Mirror QRational E2Parity E2Bridge DoubleZero L7Mod7 Burau GapFamilies"
F2="Below3000_1 Below3000_2 Below3000_3 Below3000_4 Below30000_1 Below30000_2 Below30000_3 Below30000_4"
F3="EveryFamily NewHearts Statements"
fail=0
for f in $F1 $F2 $F3; do
  lean -o "$D/$f.olean" "$f.lean" > "$D/$f.log" 2>&1; e=$?
  n=$(grep -c ': error' "$D/$f.log")
  s=$(grep -c 'sorryAx\|native_decide' "$D/$f.log")
  echo "$f.lean  exit $e  errors $n  sorry/native_decide $s"
  [ "$e" -ne 0 ] || [ "$n" -ne 0 ] || [ "$s" -ne 0 ] && fail=1
done
echo; [ $fail -eq 0 ] && echo "All 46 files pass." || echo "Some files fail: see $D/*.log"
exit $fail
