# Scientific acceptance and claim-sensitive evidence

These rules govern claims made from evidence, within the task authorized by the user. They
do not authorize research execution or impose retrospective preregistration. SKILL.md controls scope.

## Acceptance is an implication, not a verdict label

Before accepting a new or repaired principal claim, bind its statement fingerprint:
objects, domain, hypotheses, ordered quantifiers and parameter dependencies, quotient,
conclusion, physical information boundary, source revision and original obligation.
Compare that fingerprint with accepted proof homes before dispatch. A new name, invariant
reformulation or failed alternative proof does not reopen an identical proved theorem.
An actual challenge names the failing step or a counterexample on the same domain.

The producer supplies a dependency-closed proof and the first unmet implication toward
the original target. A different reviewer reconstructs the decisive implication from the
statement and definitions, rather than following the producer's conclusion or replaying
its code. The reviewer records its own derivation, a hypothesis-breaking/boundary control,
and why that control distinguishes the claimed conclusion from a weaker nearby one.
Independent implementation alone is insufficient when both routes make the same logical
substitution. Use the applicable obligations below; document why an omitted one is irrelevant.

For a real/complex or representation bridge, retain the structure used by the printed
problem. Complex-linearity alone does not make Hilbert-Schmidt inner products of images
of Hermitian inputs real, so it does not justify equality of the full complex operator
norm and the norm restricted to Hermitian inputs. Prove the needed preservation/real-form
identity at the consumed hypotheses; a finite probe of maps cannot establish it for all
maps. A false universal bridge leaves a valid theorem on the encoded space intact while
its transfer to the printed model remains REVIEW_REQUIRED.

Any unresolved correctness or scope defect blocks the affected claim, regardless of an
ACCEPT/PASS-WITH-NOTES heading. A non-correctness editorial note may remain with a reason.
After a substantive repair, review the final repaired statement and proof at their new
hashes. Root's repair and a clean build do not inherit the old review. Integration then
checks the diff, dependencies and manuscript consumers; a changed dependency marks those
consumers REVIEW_REQUIRED until the exact affected implication has been reconciled.
Unrelated accepted claims retain their bindings and need no wholesale re-audit.

Use [the acceptance packet](claim-acceptance.md) and `scripts/claim_acceptance.py` before
promoting a principal scientific claim. It checks completeness, revision bindings and
declared review blockers; it cannot prove mathematics or detect a dishonest declaration.
Its output is ELIGIBLE_FOR_INTEGRATION, never mathematical PASS. Record the actual review
derivation in the single shared record, not a new per-claim narrative Markdown.

## Lean checks: bundled base, no added axioms, complete proofs

The standing requirement for all future formalisation is complete, end-to-end
formalisation of the original mathematical target, with no unproved mathematical
premises left for a reader to accept. Formalising representative lemmas, a numerical
certificate, an abstract interface or only the final step does not satisfy this target.
The full chain of definitions, existence/well-definedness results, reductions, bridges,
every quantified case and every requested conclusion must be covered by checked Lean
proofs, including all non-bundled prerequisites back to the permitted bundled base.

Completion is unconditional with respect to added premises: if the requested conclusion
is `C`, exporting `H -> C` leaves the task OPEN until `H` is proved and `C` is obtained
without that extra premise. This includes hypotheses inherited from another file,
unproved conjectures, assumed existence/regularity/consistency, and data or certificates
asserted correct only by external code or prose. The original theorem's explicitly
stated domain hypotheses must be faithfully formalised, not silently removed or enlarged;
an application to concrete objects must prove that those objects satisfy them. A
conditional or abstract result may be supporting work, never completed formalisation of
an unconditional target. Required assumptions of an imported bundled theorem must also
be discharged at its use; the permitted bundled foundations below are the only axiom base.

Every Lean check starts only from the libraries shipped with the pinned Lean toolchain
(for example `Init`, `Std` and `Lean`). Mathlib and other third-party proof or tactic
libraries are not part of that base. Do not import them directly, through a local wrapper,
or through precompiled artifacts. A module name alone proves no provenance: resolve the
entire import closure to actual paths and pin the toolchain, bundled libraries and every
local source/build input. Use an isolated project/search path with no external packages;
rebuild owned local modules from the audited sources. Do not shadow or patch bundled
modules, alter the kernel, or reuse unverifiable `.olean` files. Local definitions and
lemmas are allowed only when their full dependency closure satisfies these same rules.

Missing mathematics is work to do. Define the original objects faithfully and prove every
missing lemma and bridge from the permitted base; a cited paper or an unavailable library
theorem is not a Lean proof. Preserve the original domain, hypotheses, quantifiers,
conclusion and entire conjunction. Do not replace the target with a finite example,
weaker statement, tautology or a model whose fields already assume the desired conclusion.
An abstract theorem may use the original hypotheses; any new mathematical hypothesis,
`class`/`structure` field, instance or parameter requires a proved instantiation for the
original objects before the original claim can be accepted. An implication from an
unproved premise is conditional progress, never a discharge of that premise.

No self-created axioms or postulates are permitted anywhere in the submitted local source
closure, including unused declarations, wrappers, opaque declarations without a checked
body, or assumptions disguised as definitions/instances. Ban `sorry`, `admit`, `sorryAx`,
`native_decide`, compiler-trust/native-evaluation axioms, and any unsafe or external
mechanism used in place of a kernel-checked proof. Do not suppress diagnostics or change
checks to conceal these. Ordinary proof-producing tactics and kernel-reduced `decide`
are allowed when they come from the permitted base and leave fully checked proof terms.
Lean's bundled foundational axioms `propext`, `Classical.choice` and `Quot.sound` may be
used and must be reported by their actual dependency sets; they are not permission to
introduce additional axioms. Verify their bundled origin, not just a matching printed name.

Acceptance requires all of the following on the final pinned inputs:

1. Compile the named target and every owned dependency with the unmodified toolchain;
   keep the actual command, environment/import-path bindings, diagnostics and source hashes.
2. Obtain Lean's own hole diagnostics and per-declaration `#print axioms` evidence for
   the target and all locally introduced declarations, including helpers, definitions,
   instances and generated declarations that can carry proof dependencies. Reconcile the
   inventory against the elaborated environment, including namespace/private/modifier
   cases; do not let an incomplete regex silently omit a declaration. Parse both an empty
   axiom set and the nonempty form; missing, unknown or unparsed results are NOT-CHECKED.
   Report the exact sets and reject every axiom outside the three bundled foundations.
   Source scans are supplementary checks, never the authoritative hole/axiom counts.
3. Have an independent reviewer check the full statement and dependency/instantiation
   obligations against the original claim, including hidden hypotheses and vacuity.
   Require no residual obligations, conditional dependencies or NOT-CHECKED portions of
   the original target before calling it completely formalised. Deliver the complete
   source closure, exact toolchain/environment pins, final exported theorem names and
   reproducible checking instructions/logs so an independent mathematician can rerun the
   kernel check and inspect the correspondence with the stated mathematics. A status
   label, informal consensus or compiled fragment cannot establish this level of truth.

Do not skip a dependency, proof branch, import/axiom audit or fidelity check to save time,
tokens or effort. Reuse evidence only for identical bound inputs and complete coverage.
If a required step remains unavailable or unfinished, retain the exact obligation as
OPEN/PARTIAL and continue authorized target-preserving work; no PASS or "kernel verified"
claim is permitted for that obligation. A timeout, SKIP, source scan or exit code zero
does not satisfy it. This rule supersedes older Mathlib-based examples and temporary-hole
advice. The legacy `lean_kernel` channel does not itself audit the full import closure or
per-declaration axiom sets; its PASS alone cannot establish acceptance under this contract.

## Required tests follow the claimed conclusion

| Claim type | Required decisive review |
|---|---|
| Limit, Cauchy failure, phase competition | Expand the quantifiers with fixed/varying parameters. A non-Cauchy proof supplies one positive separation and witnesses beyond every tail in a common observable/embedding. A finite crossover proves only finite-volume incompatibility. Check whether each proposed subsequence is unbounded. |
| Uniform approximation or limit interchange | State the norm, local/global observable, parameters, time window and order of limits. Bound the remainder uniformly on that domain. Growing Taylor coefficients alone do not prove failure at fixed time, of every effective model, or of a proposed interchange. |
| Environmental decoding or objectivity | List the full label alphabet, prior, fragment dimensions and actual conditional states. Prove the required distinguishability/POVM error on that alphabet. Equality to reference states does not establish their orthogonality. A feature of a label is a different task. Check same-feature/different-label states, capacity and correlated fragments. |
| Quantitative bound | Re-derive constants using one explicit convention table: half/unhalved trace norm, operator/normalized Hilbert-Schmidt norm, prior weights, sum/max of fragment errors, and finite/all-time window. Check a nonzero exact small instance, not just zero-error or asymptotic cases. |
| Effective generator or algebra identification | Distinguish compression PLP from restriction L restricted to C; restriction requires invariance. Verify positivity, unitality and the claimed rates. Distinguish covariant kernels from invariant numerical spectra, pure-noise from full-generator fixed algebras, and fit from physical identifiability. |
| Global optimization or classification | Separate existence, value, one attainer, every optimizer, uniqueness and Hessian claims. Check the actual continuous/complex domain, quotient, zeros, ties and endpoints. A correct value does not certify the fibre. |
| Equivalence, nesting or operational separation | Type both predicates on the same declared objects and quantifiers. Prove each claimed direction separately; for a finite comparison, retain the four joint member sets and both directed differences. Zero B-and-not-A establishes only that directed inclusion, not equivalence or no separation. Per-code and existential-code tasks are different claims. |
| Reduction or complexity | Give the forward/backward map, realizability, encoding and objective preservation on the identical domain. Combine monomials sharing a support before squaring. An enlarged Boolean relaxation is not the original physical family or an NP-hardness reduction. |
| Genericity or discriminant | Specify ambient family and exceptional set. Distinguish global maxima from all stationary points, an algebraic container from an exact locus, and examples/open sets from generic coverage. Check off-slice branches and continuous critical sets. |
| Exhaustive alternatives or provenance no-go | Write the predicates before claiming a dichotomy; prove coverage and, if asserted, exclusivity. Nonuniqueness of catalogues and incompatibility of their optimizers are different predicates. A no-go for weak declared premises leaves richer original physical provenance open. |
| Exact computational certificate | Every deciding root count, isolation, sign and coverage step has exact/certified evidence. Decimal roots, grids and numerical tolerances only propose candidates. Independently recompute the deciding quantity and test a known rejecting instance. |

## Contradiction and propagation gate

Before closing or forbidding a research route, match the negative certificate to the
original statement fingerprint. Classify a failed method, wrong instrument/proxy,
missing source/input and a refuted conjecture separately. None proves that every
target-preserving method or broader sensible question is impossible. Historical
"unclosable"/"never reopen" rules require that same-statement implication before reuse.
A known scoped result may be reused without re-proving it; a different mechanism may
attack the original aim while the failed identical construction stays closed.

Before a scientific integration or manuscript release, inspect all live occurrences of
the affected statement and dependency closure: theorem/proof, abstract, conclusions,
claim map and current plan. Remove current OPEN/proved or refuted/accepted contradictions;
keep historical versions explicitly superseded. Bind the final integrated source revision
to its review. If the live source has changed since the audit, report UNREVIEWED_DELTA;
an old counterexample refutes the old formulation, not every possible later repair.

Missing reviewer identity/entry, stale final hashes, an unresolved MAJOR, a counterexample,
or a scope-changing substitution means no promotion. Administrative recording success,
certificate replay totals, compilation, page count and a list of PDF copies do not settle
that decision. Existing recorded valid restricted progress is not discarded because a
stronger assertion failed. Contribution-delivery.md owns journal-standard integration;
workflow/ledgers.md owns the substantive shared record.

## GPU evidence routing

[GPU workload selection](gpu-compute.md) owns numerical precision, certified filtering,
CPU/exact cross-checks and runtime receipts. GPU arithmetic, backend smoke tests, high
utilization and successful commands do not add a verification channel or lower any gate.
Approximate screening remains candidate evidence unless its coverage/error guarantees
satisfy the original claim; exact-domain classification still requires completeness.

## 6. Evidence, not assertion

- Every evidence count in prose must have a dated, scope- and source-bound measurement. Reuse a
  verified measurement when those bindings remain current; rerun when the underlying input changed
  or freshness matters. Disclose historical measurements as historical, never as a fresh run.
- A classification claim prints its **member set**, not only its size. Measured: two independent routes
  agreed on the number `12` while the sets differed by one element each way. A count is a lossy summary of
  a set, and a lossy summary that agrees is not agreement.
- **Lean counters come from Lean, not from a token scan.** Use its own `declaration uses 'sorry'` warning
  and a per-declaration `#print axioms` probe. Measured against a truth of 2: a naive grep said 6, a
  comment-stripping scanner said 3 — and the engine's own scan is a raw regex that fails a clean file for
  *stating* that it contains none of the forbidden tokens. Worse, `native_decide` introduces an axiom
  carrying no token to count, so the token scan misses it in the dangerous direction: a **false PASS**.
- **Grep the rendered artefact, not only the source.** A phrase deleted from the `.tex` survived a line
  break and stayed visible to the reader while the source grep returned zero.
- A criterion must be **satisfiable before it is frozen**: take one object of each kind, ask which verdict
  the criterion demands, and if any answer is "none" it is not yet a criterion. A criterion with a closed
  verdict set that *also* forbids leaving an object without a verdict makes the honest answer illegal —
  and therefore rewards inflating a headline number.
- For new prospective work, specify substance tests `S1`–`S4` (non-triviality, depth, completeness,
  consequence) together with the criterion before evaluating its outcome. In a retrospective audit,
  label newly added tests as retrospective; never invent an earlier freeze or discount an existing
  correct theorem merely because this protocol did not precede it. Truth alone does not establish
  scientific consequence.
