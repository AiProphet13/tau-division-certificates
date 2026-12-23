# PRIME–EDEN: first exact-integer-division separator
Date: 2026-12-20. Computational certificate, two independent exhaustive implementations.

## Theorem
Define tau(m) as the least number of binary additions, subtractions, and
multiplications to obtain m starting with the single constant 1. All
intermediates are integers, values can be retained indefinitely, and earlier
values may be reused. Define tau_div(m) by also permitting nonzero exact
integer division (a/b only when b divides a). No intermediate magnitude
bound in the main result. Then

    min { m positive integer : tau_div(m) < tau(m) } = 311,
    tau_div(311) = 7, tau(311) = 8.

Moreover the entire first separation layer contains 15 integers, all with
(tau,tau_div)=(8,7):
311, 3159, 3279, 3280, 3281, 3282, 3285, 3321, 3362, 32258, 33282,
98304, 559872, 839808, 2147483648.

This is a statement about exact integer division, not arbitrary rational
intermediates, and is not claimed to resolve the Shub–Smale tau conjecture.

## Witnesses for 311
With division:
2=1+1; 3=2+1; 5=3+2; 25=5*5; 625=25*25; 622=625-3; 311=622/2.

Without division:
2=1+1; 3=2+1; 4=2+2; 12=3*4; 13=12+1; 156=12*13;
312=156+156; 311=312-1.

## Why the search is exact
There is no loss in storing positive magnitudes of values: the absolute value
of any nonzero integer sum/difference is a sum or positive difference of
operand magnitudes. Multiplication and exact division preserve absolute
magnitude in the corresponding operation. A zero cannot create a new positive
magnitude by use in a legal operation. Recreating an already available
magnitude also cannot increase future possibilities. Thus a shortest program
can be normalized to add precisely one new positive number per instruction,
without increasing its length. Conversely each normalized state transition is
a legal program operation.

Let S_k be all sorted sets of obtainable positive magnitudes of size k+1
obtained in k instructions. Starting from S_0={{1}}, enumerate all unordered
pairs a<=b in each set K and all positive new outputs a+b, b-a, a*b, and
(if enabled and a divides b) b/a. Insert each output into K, and deduplicate
the resulting sets at the same layer. Induction gives exact reachability:
every generated transition is legal, and every normalized program's
next step occurs in the enumerated transition choices. Record the first
layer at which each integer occurs. The C++ implementation separately
enumerates all ordered operand pairs, without the Python helper function.

Unrestricted enumeration through depth 7 is finite even with no cap:
after the first gate maximum magnitude is 2, thereafter it is bounded by
squaring (which dominates doubling for maxima >=2). The maximum magnitude
at depth 7 is 2^64; the C++ implementation uses unsigned 128-bit arithmetic,
so every candidate before the terminal layer fits, including 2^64.
The Python implementation uses arbitrary-precision integers.

## Complete uncapped census
Counts of exact-layer value sets and cumulative reachable integers:

| Depth | Pure states | Division states | Pure integers | Division integers |
|---:|---:|---:|---:|---:|
|0|1|1|1|1|
|1|1|1|2|2|
|2|2|2|4|4|
|3|8|8|9|9|
|4|59|59|26|26|
|5|663|669|102|102|
|6|10609|10913|562|562|
|7|225219|238570|4363|4378|

The cumulative first-hit costs are equal for every reachable integer through
depth 6, and at depth 7 the difference consists exactly of the 15 listed
integers. Each is unreachable by pure operations through seven, and has
a seven-step division witness plus an eight-step pure witness reconstructed
and explicitly replayed in the Python certificate.

For every integer 1 through 310, the pure first-hit cost is at most 7, and
the division first-hit cost agrees. Consequently no deeper search could
reveal a smaller separator: every smaller integer's minimum is already
decided. This supplies the claimed unrestricted smallest positive integer,
not merely the smallest in the earlier 100000-bounded experiment.

The earlier cap=100000 run yields 549 reachable integers at depth 6 and
3609 / 3621 at depth 7; its difference is the first 12 listed integers.
Reported 71 and 734 earlier prefix-state counts correspond to cumulative
pure layers through depths 4 and 5 respectively; the table above counts
full state frontiers, not only expanded prefixes.

## Reproduction
    python tau_exact_division.py
    g++ -O3 -std=c++17 tau_exact_division.cpp -o tau_exact_division
    ./tau_exact_division

The Python JSON includes exact layer counts and full explicit witnesses
for each separator, plus the frequency of the minimum cost among m=1..310.
The C++ textual report proves the complete layer census and the lower bounds;
the 8-step upper bounds are checked on the Python side. Neither code relies on
a heuristic beam or a magnitude cap for the main statement. No claim about
publication novelty or formal Lean kernel checking is made.
