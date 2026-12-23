# Straight-line division certificates: 311, 97,655 and 2^127

Source: two packs made on 2026-12-20 during AI-assisted sessions (PRIME-EDEN). The originals are two zips:
- `PRIME_EDEN_TAU_Division_311_Certificate.zip` (8 KB). Its files are in `tau-311/`.
- `PRIME_EDEN_Gap_Two_97655.zip` (628 KB). Its files are in `gap-97655-and-2pow127/`.

Everything here is a byte-for-byte copy of what is inside those zips (no executables). The exact rules of the number game (which steps are allowed) are in `tau-311/TAU_Division_First_Separator.md` and `gap-97655-and-2pow127/GAP_TWO.md`.

## What the packs say

| Claim | Steps with exact division | Steps without | Scripts |
|---|---|---|---|
| Smallest number where exact division saves 1 step: 311 | 7 | 8 | `tau_exact_division.py`, `tau_exact_division.cpp` |
| Smallest number where it saves 2 steps: 97,655 | 8 | 10 | `gap.py`, `gap9.py`, `witness_check.py`, `verify_result.py` |
| 2^127 | 9 | 11 (depths 8 and 10 excluded) | `tower.py`, `checktower.py` |

## I re-ran them on this PC (2026-12-22, Python 3.12, g++ 16.1), each inside a time and memory cap

| Script | Result | Seconds | Against the pack's own log |
|---|---|---|---|
| `tau_exact_division.py` | smallest gain 311; uncapped run confirms 15 gains at depth 8 | 2.1 | matches |
| `tau_exact_division.cpp` (needs `-include cassert` on g++ 16.1) | `SMALLEST_GAIN 311`, same state counts | 1.3 | matches |
| `gap.py` | 467 gains up to the cap, first 3158 | 2.4 | matches |
| `gap9.py` | first gain 97655, same list | 22.1 | matches |
| `witness_check.py` | covered 97649; missing 74587, 82571, 91639, 94343, 94409, 96587 | 4.2 | same six numbers as the pack's `small.log` |
| `verify_result.py` | "Both explicit programs replayed. Census summaries and exception checks agree." | 4.4 | agrees |
| `tower.py` | 2^127: depth 8 excluded, depth 10 excluded | 0.7 | matches |
| `checktower.py` | zero states left at depth 8 (with division) and depth 10 (without) | 1.9 | matches |

Not run: `verify9.cpp` and `small.cpp` (they compile, but need state files that were not re-generated).

## What this is and is not

- These are exhaustive searches written by the pack's own scripts. My re-run shows the printed numbers match the packs' logs. It is not a Lean proof.
- Whether these numbers are new (a literature check) was not done.
- I did not write an independent implementation, and I did not re-derive what every log line means.
- Run any script with `py -3.12 script.py` from its own folder. C++: `g++ -O2 -std=c++17 -include cassert -o x.exe file.cpp`.
- The lab Matrix A7 already carries copies of these checks as certs `tau311`, `gap97655` and `tower2_127`.
