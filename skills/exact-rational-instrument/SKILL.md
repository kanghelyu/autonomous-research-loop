---
name: exact-rational-instrument
description: Decide a claimed extremum, partition, or locus over a declared finite/rational domain with exact arithmetic, so the verdict is a proof-per-datum and not a search result. Use when a claim is of the form "the maximum is X", "the set where c* > 0 is S", "the maximiser is u", or "the locus is contained in H", and the data are rational. Covers instrument calibration, the anti-false-positive control, eliminating a variable by solving a conic exactly, naming a net's bias direction, and comparing two independent routes on their COMMON domain.
agent_created: true
---

# Exact-rational instrument

For deciding claims like *"the maximum over the box is 30 members"*, *"the tilt is a maximiser at
exactly these data"*, *"the locus is contained in this union"* — where the domain is rational or
finite. The deliverable is a transcript in which **each datum's verdict is exact** and the controls
are printed, so the reader can re-derive any line.

## Non-negotiables

1. **Calibration before any number.** Pick ≥4 data whose answers are already decided independently
   (by another run, another theorem, or hand computation) and print `verdict / expected / OK`.
   Exit non-zero if any mismatches. A maximality or containment instrument that has never reproduced
   a known answer is not an instrument.
2. **Anti-false-positive control.** A set called "the solutions of `E = 0`" must be re-substituted:
   print **how many members have `E != 0`** — it must be `0`. This is the check that catches an
   elimination or sign error that produces a plausible-looking set of the right size.
3. **A net's negative side is not a theorem.** Any route that scans a grid or rationals can only
   MISS. Say so in the transcript, name the direction (a grid can only under-estimate a maximum;
   only over-estimate nothing), and then remove the weakness where you can — usually by an
   exhaustive exact test (each datum exact + finite domain ⇒ no net) or by an identity.
4. **Two routes must be compared on their COMMON domain.** If route A solves for a variable over all
   rationals and route B restricts it to a grid, their sets are *not* equal and inequality is the
   check being wrong, not the mathematics. Restrict and re-compare.
5. **Every predicate names the object it quantifies over — and it must be the SELECTED one.** When the
   claim is about "the algebra/point/locus the criterion picks", the predicate has to range over that
   object, not over a convenient fixed one. Measured failure (2026-09-27): a containment predicate
   `E_V(C) ⊆ C` was evaluated with the *fixed* computational (all-`z`) MASA in the role of `C` — both
   the projectors iterated over and the "is it diagonal" test used the standard basis. It passed
   calibration and reported `1458/1458`, while the condition the cited theorem states, read against the
   box's own maximiser `C(V)`, is a *different proposition* that happened to give the same number. A
   second predicate built on the same slip was wrong outright: `81/1458` reported, `958/1458` correct —
   and the correct value then showed the third "reading" was not independent at all but *identical* to
   the first. **Calibration cannot catch this class**: name the object each predicate ranges over in the
   transcript header, and re-inspect it whenever the claim says "the one selected".

## Recipe

1. **Fix every convention from source** before computing: what the functional is, what the
   coefficients are (trace coefficients vs expansion coefficients differ by a constant factor read
   off `Tr(σ_μσ_ν) = 2δ`), which branch of a piecewise formula is in force *for that datum*. Mixing
   branches is the most common silent error — the value can be arithmetically right and the reading
   wrong.
2. **Eliminate a variable analytically** instead of scanning it. If the functional is a quadratic in
   one variable `y` with rational coefficients, its roots are rational exactly when the discriminant
   is a perfect rational square: solve, then substitute back. This turns a scan into an exact set.
3. **Decide maximality with an exact test, not a sample.** For a quartic `M(t)` clear denominators
   and test `M(t) >= 0` on `ℝ` exactly: positive leading coefficient plus every squarefree factor of
   odd multiplicity real-root-free (Sturm / root counting), and handle the parameter values that a
   `t = tan(θ/2)` substitution misses (here: the single line `p = 0`).
4. **Upgrade a box fact to an identity** where possible. With `sympy`, subtract the claimed closed
   form from the definition and simplify to `0`; state the resulting root condition for *all*
   parameters, not just the grid.
5. **Slice by hand where the structure collapses.** Setting a parameter to `0` often kills a term
   (e.g. a coupling `R = 4αβg₁g₃ = 0`) and turns a two-variable circular problem into a convex
   quadratic in one variable, whose maximum is at an endpoint. That yields an exact statement about a
   whole slice, covering irrational points that no exact per-datum test can reach.
6. **Print member sets, not sizes**, and derive the structural sentences *from* the printed set
   (`all(...)` over the set), never assert them in advance.

## Failure modes this skill exists for (each cost a round)

- **Sign or branch slip in the elimination** ⇒ a set of exactly the expected size in which the
  defining equation is *never* satisfied. Caught only by control #2.
- **Prose contradicting the printed line** — a filter or header that says one thing while the print
  shows another, or a printed count that does not match the domain's size (e.g. "19 of 16"). Grep
  your own output for counts and re-read them.
- **Mis-stated check** compared over different domains (control #4) printing a failure that is
  spurious.
- **`math.isqrt` / exact-square tests on a `Fraction`** — convert with `.numerator // .denominator`
  only after checking the denominator is `1`.
- **`sp.expand(diff) == 0` is not an identity test** when denominators survive: use
  `sp.Poly(sp.cancel(sp.together(e)), *syms).is_zero`. And never `nsimplify` for identity checking —
  it returns numerically-equal but structurally different expressions.

## Output shape

One script plus one raw transcript, the script's and transcript's `sha256`, `rc`, wall time, and a
**second run** compared byte-for-byte. Then a short record: what was decided, what was **not**, the
member sets, and the round's own instrument errors.

## Re-implementation controls (added 2026-09-29, from a rebuild that cost a round)

A file that re-implements an evaluator the project already has (`Phi^p`, a functional, a norm) is the
single most dangerous object in an exact-arithmetic transcript, because **every** number below it
inherits its errors and the numbers still look like arithmetic. Three defects of that kind were found
in one instrument, each of which produced a plausible verdict and none of which any existing control
above would have caught:

1. **The exponent must apply to the sign too.** Near a base point a signed quantity satisfies
   `|d|^p = (sgn(d0) d)^p = sgn(d0)^p d^p`. Multiplying by `sgn(d0)` for *every* `p` is right for odd
   `p` and wrong for even `p`, and at `p = 2` it turned the corner's `Phi^2` into an exact `0` against
   a true `sum |d0|^2 = 48` — a sum of squares reported as zero. **Control:** cross-check the
   re-implementation against the ORIGINAL evaluator at the base point *and* at one moved point, for
   every `p` in use, before any downstream number is computed. A moved point needs its own guard: print
   that no sign changed on the way there, or the polynomial reading is not the function.
2. **A second difference is not a first difference.** `(f(+2h) + f(-2h) - 2 f(0)) / (2h)^2` — the
   `-2 f(0)` is the whole content of the second derivative. Dropping it leaves `(f(2h) - f(-2h))/4h^2`,
   which for a critical point (`f' = 0`) is ~0 *by construction*, i.e. exactly where you would then
   report "degenerate" or "undecided". Also check the loop: nested sign combinations can evaluate the
   same diagonal twice.
3. **A verdict must be total.** A definiteness test that answers `None`/`undecided` on a zero pivot is
   not a mathematics. By the principal-minor criterion, a vanishing leading minor means **not** negative
   definite (for semidefiniteness, allow `>= 0` over *all* principal submatrices and read the kernel
   dimension off the rank). Three answers that all mean something — definite / semidefinite + kernel /
   not semidefinite — beat a fourth that means "ask again".
4. **Finite differences cannot decide a quantity that is on the boundary.** If the true determinant is
   exactly `0`, the step's own `O(h^2)` term decides its sign and the verdict is an artefact of `h`.
   Tell the two apart **by watching the limit**: a real one settles on a nonzero value (here `-64^2 =
   -4096`), an artefact vanishes like `h^2`. State which one you found, because a claim of "not a local
   maximum" built on the wrong one is a claim about the harness.

## When a closed model appears, make it PREDICT

A formula fitted at one datum that reproduces that datum is a **description**. Before recording it:

- **Generalise it in every parameter by derivation, not by fitting**, and check each entry against the
  instrument at several parameter values, including the value where a term disappears (`K = 0` reduced
  the model to the unperturbed case, a free extra control).
- **Write the prediction down, then run it out-of-sample.** Here a coefficient `F_K(r)` fitted at
  `K = 1/2` predicted a sign flip, and nine values of `K` from `0` to `3` matched it at two values of
  the exponent. Report the flip point and the values on both sides of it, not an average.
- **State the implication in the direction that holds.** A second-order sign statement is LOCAL; a
  family scan can win at a DISTANCE. The honest form was one-way: `F > 0  <=>  a nearby member wins`,
  while `F < 0` says only that the base point is still a local maximum — it does not forbid a distant
  member from winning, and there was exactly one such case, which is named with its numbers rather than
  dropped.
- **Give every scan family a POSITIVE control**: a datum that must win, so a "no win" row is a
  measurement and not a blind spot. Here an `xz`-type datum won at the earliest exponent tested, at the
  very site a gradient computation had named — which is what made the `xy`-type no-win rows mean
  something.
- **A calibration mismatch is not automatically a defect — check WHICH OBJECT the published number
  belongs to before calling anything a mismatch.** Two rounds of this went wrong in the same way. First:
  comparing a re-implementation at `n = 4` against the project's published row computed at `n = 3`.
  Second, worse: a published `+2.72 %` was attributed to the *chain* and reported as an irreproducible
  discrepancy, when the sentence it came from attributes it to a different datum (the 3-local one at
  `n = 3`) — the number was right and the object was wrong, and re-running reproduced it to three
  decimals (`+2.7218 %`). This is the oldest failure shape in exact-arithmetic work: **names right, objects
  wrong**. So: (i) calibrate the family/scan implementation against at least two numbers the project
  already publishes, and print `published / mine / agree`; (ii) when a mismatch appears, first re-read
  *which datum, which `n`, which scaling* the published number belongs to; (iii) only then call it a
  defect or an open question.
