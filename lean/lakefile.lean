import Lake
open Lake DSL

package goldenHeart where

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "b19a33db3379b26e9dd8e640ee93c4f0548fca0a"

@[default_target]
lean_lib GoldenHeart where
  roots := #[`Parity, `Obstruction, `Orientations, `Criterion, `Pair943, `Counterexample, `Paper, `NoteA, `Doree, `Twisted, `Presentation, `Golden, `F3, `Mech, `Congruence, `Heart, `HeartExtras, `GoldenAll, `Seed, `LambdaCriterion, `Census, `Germination, `Palindrome, `Seeds, `Sterile, `Converse, `Knots, `Mirror, `QRational, `E2Parity, `E2Bridge, `DoubleZero, `L7Mod7, `Burau, `GapFamilies, `Below3000_1, `Below3000_2, `Below3000_3, `Below3000_4, `Below30000_1, `Below30000_2, `Below30000_3, `Below30000_4, `EveryFamily, `NewHearts, `Statements]
