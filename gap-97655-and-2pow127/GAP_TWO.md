# The first saving of two arithmetic operations
The least positive integer m with tau(m) - tau_div(m) >= 2 is 97655 in the
following model. Start with 1, reuse values freely, and pay one per binary
+, -, * or (only in the second model) exact integer division. Operations are
counted in total. No bound on intermediate magnitude. The certificate is
computational, with no claim to novelty. Ordinary division allowing fractions
is outside this statement.

## Explicit upper bounds
Division program, successive outputs
2=1+1, 4=2+2, 5=4+1, 25=5^2, 625=25^2, 390625=625^2,
390620=390625-5, 97655=390620/4.
Pure program
2=1+1, 3=2+1, 4=2+2, 9=3^2, 81=9^2, 78=81-3, 312=78*4,
313=312+1, 97656=312*313, 97655=97656-1.

## Exhaustion and global minimality
Signed programs can be simulated on absolute magnitudes by choosing the
appropriate sum or positive difference. Zero and duplicates introduce no
needed new magnitude. A shortest program for a single output therefore has
one new positive value per step. Each prefix is represented by its sorted
value set. See TAU_Division_First_Separator.md for the base induction.
In a shortest program the last operation must read the penultimate value
or that instruction could be deleted. It can read it twice. This fact makes
the final two steps cheap to enumerate and accounts for all minima.

1. Up to 7 operations with division every reachable integer has pure cost at
most one higher. The prior 15 exceptions have explicit 8-step pure witnesses.
2. gap.py uses every 6-operation prefix and all two-step endings, with the
penultimate output used in the last step. Intermediate 7-step results are
already included. Through 8 operations there are 46154 pure and 46621
division-enabled integers. gap9.py uses the same argument from every pure
7-step prefix. The 652227 pure integers through 9 exclude 36 of the 467
extra division outputs through 8. The least excluded is 97655. It cannot be
reached in 7 with division, as checked by fullstates.py. This gives the exact
costs 10 and 8. The other 35 have a gap of at least two, without an asserted
exact pure cost here. For every smaller m reachable through 8 with division,
the gap is at most one.
3. For m with division cost at least 9, a pure upper bound of 10 suffices.
small.cpp is a bounded search ONLY for constructive upper bounds. Its output
pure10_witnesses.txt covers 97649 integers from 1 through 97655.
witness_check.py independently checks the constructive closure inside each
supplied set of at most 11 elements including 1 and the target. It allows
the supplied numbers to be in any order. Every newly reached number can
be emitted once, costing at most 10 steps altogether.
4. Six exceptions to that construction remain. They are 74587, 82571,
91639, 94343, 94409, 96587. Each has a pure program of at most 11 steps,
by adding 1 to the supplied construction of its predecessor. For each, the
division cost is at least 10. fullstates.py rules out costs through 7.
verify9.cpp checks every eighth and necessary ninth operation from the
238570 division-enabled seven-step states and finds no hit. Thus these six
also save at most one step. This completes the argument for all smaller m.

The C++ check additionally confirms the pure exclusion through 9 of 97655.
Seven-step values are at most 2^64. Eight-step products above 128-bit
range can only be 2^128 itself. That value cannot give any target tested in
one further operation with a previous operand <=2^64 (self-division gives 1).
The code skips that square. Sums in the last step can be skipped whenever either operand exceeds the target limit. The original run evaluated unsigned sums. Even a wrapped sum cannot hide a small true result since all operands are positive. Products
in the last step are filtered when either positive operand already exceeds
the largest queried target. Python's independent pure exhaustion uses
unbounded integers throughout.

## Power of two check
tower.py and checktower.py separately exclude depth 8 with exact division
and depth 10 without for 2^127. The latter uses depth-first enumeration
with no state merging. At a positive gate count the largest value M>=2
grows at most to M^2 in one instruction. This yields a sound backward
threshold. It is sufficient to check the final operation by inverse operands.
Nine operations suffice with division by forming 2, squaring seven times
and dividing by 2. Eleven suffice without via the exponent chain
1,2,3,5,10,20,40,42,84,126,127 after forming the base 2.
These finite results carry no claim about the asymptotic gap.

## Reproduce (Python 3.10+ and GNU C++17, assertions enabled)
    python tau_exact_division.py
    python gap.py
    python gap9.py
    python fullstates.py
    g++ -O3 verify9.cpp -o verify9
    ./verify9 < full0.txt > pure9.log
    ./verify9 div < full1.txt > div9.log
    python verify_result.py
    python tower.py
    python checktower.py
To regenerate the supplied constructive witness file, before verify_result.py run
    python make_states.py
    g++ -O3 small.cpp -o small
    ./small
The full0, full1 and states7 plain text intermediate files are regenerated
locally. Run in the extracted folder. The bundled logs record the original run.
