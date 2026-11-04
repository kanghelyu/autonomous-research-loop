# Editorial workflow: turning existing results into an article

The tables are internal working tools; scale them to the complexity of the task. The finished article should not be cluttered with result IDs, work logs, or verification-status labels.

## 1. Inventory the material and establish a fidelity baseline

Preserve the original statements and existing proofs. Do not treat the reorganized text as the sole source of mathematical facts. For the results that carry the contribution, record:

| ID | Original location/version | Objects, hypotheses, and quantifiers | Exact conclusion | Evidence and dependencies | Editorial treatment |
|---|---|---|---|---|---|
| R1 | Location in the original manuscript | Conditions that affect the scope | Do not substitute a slogan | Proved here/cited/conditional/conjectural/computational | Retained, restated, merged, or presented as a corollary, with reasons |

Distinguish finite from infinite, local from global, pointwise from uniform, almost everywhere from everywhere, existence from constructibility, uniqueness from uniqueness up to equivalence, a characterization of a set from equality of counts, and objectwise isomorphisms from natural isomorphisms given by specified maps. Interchange formulations only when they are genuinely equivalent. State the range of any finite verification; success in small cases does not establish a general theorem.

Editing does not automatically require an audit of every proof in the field, but a known gap must not be written as an unconditional fact. Make additions to local derivations traceable; new mathematical content needs a proof and clear attribution. If a counterexample or a change of scope is discovered, establish the correct statement before continuing the editorial work.

## 2. Identify the contribution

Ask concrete questions: What ability or conclusion would the reader lose if this paper did not exist? Does the closest prior work imply the result directly? If not, which condition, parameter, construction, or estimate is the obstruction? How does the new mechanism overcome it, and which limitations remain?

For the closest sources, use a comparison table when helpful:

| Source and exact location | Prior hypotheses → conclusion | Present hypotheses → conclusion | Actual advance | Incomparable or unresolved aspects |
|---|---|---|---|---|

Choose sources for relevance, not to meet a quota. When claims such as “first,” “resolves a conjecture,” “optimal,” or “unifies” carry the paper's contribution, check the original version of the conjecture, the strongest known results, equivalent formulations, and exceptions. Read primary sources and record their versions, theorem numbers or pages, access dates, and gaps in search coverage.

Distinguish kinds of contribution:

- **New conclusion:** identify the advance within the scope actually checked; a literature search cannot establish worldwide originality.
- **New proof:** explain the new mechanism, effectiveness, or potential for extension. Subjective elegance is not a substitute for an advance.
- **Quantitative improvement:** compare old and new bounds, parameters, constants, and extra assumptions side by side. Results under different hypotheses need not strengthen one another.
- **Framework:** exhibit the common objects, the shared mechanism, and the precise bridges recovering previous results as special cases. A shared name is insufficient.
- **Organization and explanation:** attribute existing results accurately. If an original advance has not been established, say so and continue preparing the manuscript the user requested. Use a survey format only when the user's objective already includes a survey; insufficient significance does not authorize changing the deliverable.

Literature work should serve this article, not expand into an unbounded survey. If material is unavailable, draft with wording supported by the evidence and identify missing checks in the note to the author. Do not invent references to fill gaps.

## 3. Choose an architecture suited to the results

| Natural form of the work | Possible architecture | Cases | Main risk |
|---|---|---|---|
| Short, decisive construction or contradiction | Problem and result → central construction → lemmas → conclusion | P01, P17, P20 | Imitating brevity while omitting essential steps |
| Long technical breakthrough | Main result and previous obstruction → strategy → propositions defining the interfaces → component proofs → assembly | P02, P11, P18 | Correct components that do not combine into a complete proof |
| Theoretical framework | Driving problem and an illustrative use → objects → structure theorem → applications | P08, P10, P13 | Accumulating foundations before showing their purpose |
| New tool connecting fields | An understandable consequence → bridge → tool → verification and applications | P03, P04, P05, P09 | Asserting a connection without proving the bridge |
| Exact constant or explicit construction | Previous bound → target value → certificate conditions → construction → verification | P12, P14, P19, P20 | Presenting numerical evidence as an exact proof |
| Announcement or research program | Learn from the positioning; supply proofs and scope in the full manuscript | P04, P06, P07, P15 | Using historical prestige to justify omissions |

These categories are editorial interpretations, not templates prescribed by the authors, and they may overlap. A counterexample paper also needs the exact version of the claim being refuted, the hypotheses satisfied by the counterexample, and the conclusion that fails.

For a complex manuscript, first draw a dependency graph, with arrows from a dependency to the result using it, and check for circular reasoning. Identify the decisive propositions connecting the components and verify their inputs at each use in the overall proof. A statement may precede its proof; a promised proof must not disappear permanently.

## 4. Make the main theorem usable

A reader should be able to decide applicability from the statement, without guessing conditions from the proof. Define the objects, normalizations, and conventions. Collect standing assumptions in one place and make their applicability to each theorem clear. State the order of quantifiers and the dependence of constants explicitly. Check the conditions that actually matter to this manuscript, such as parameter endpoints, low dimensions, special characteristics, boundaries, equivalence relations, maps, and effectiveness; do not mechanically fill a checklist.

Separate the central conclusion from its corollaries when that makes the contribution easier to identify. If splitting would obscure an inseparable structure, retain a unified theorem and guide the reader through it. After changing a statement, check its proof and every result that uses it. Brevity must not come at the cost of lost restrictions.

## 5. Allocate content across the four levels

Begin with a quick prototype: the exact results, a proof skeleton, the closest prior work, and an example where needed. Plain prose is acceptable; invented mathematics is not. Once the body is stable, revise the introduction and abstract to match it.

The functions of an introduction can be combined or reordered:

1. Introduce a concrete problem without surveying the whole discipline.
2. Locate the known boundary, the obstruction, and the present advance, with appropriate attribution.
3. Present an understandable result early. For a simplified version, state what has been simplified and where the complete theorem appears.
4. Explain why the key idea overcomes the obstruction and where traditional methods fall short.
5. Give actual consequences and identify the range not yet covered.
6. Describe sections by their role in the argument: “establishes compactness to obtain a limit” is more informative than “contains several lemmas.”

Do not require a six-paragraph introduction, a four-sentence abstract, a theorem on the first page, or a fixed number of lemmas. Examples first and results early are compatible: give only the smallest example needed for understanding, move promptly to the result, and leave complicated details to the body. A representative corollary can introduce a difficult theorem, but the main result still needs a complete statement.

Retain restrictions that determine the abstract's scope, such as smoothness, finite dimension, semistability, a specified parameter range, or dependence on a conjecture. Full definitions of standard terminology may be omitted; decisive hypotheses may not. Replace cumbersome terminology with a faithful description, not an inflated slogan.

## 6. Help the reader follow the proof

Explain the current goal, why a particular estimate or construction is chosen, which conditions it uses, and how its output will be used next. Distinguish the new mechanism, technical verification, and assembly, and connect all three in the overall proof.

Apply targeted checks to the kinds of arguments actually present:

- **Analysis:** dependence of constants, order of parameter choices, topology of convergence, compactness and interchange of limits, and initial and boundary conditions.
- **Algebra and geometry:** characteristic of the base field, finiteness, separatedness, descent and gluing, specified maps and commutativity, and conditions for passing from local to global statements.
- **Number theory:** uniformity, exceptional sets, effectiveness, integrality and primality conditions, local and global hypotheses, and the scope of previously established theorems.
- **Combinatorics and probability:** the model, probability space and independence, asymptotic parameters, and the distinction between existence and explicit construction.
- **Computation and formalization:** exact versus floating-point arithmetic, a bounded search versus a universal statement, certificates and materials needed to rerun the work, and agreement between the formal statement and the prose. State honestly when something has not been run.

Routine calculations can be compressed if key equalities and a reproducible route remain available. Give difficult bridges more explanation rather than distributing detail evenly. An appendix is still part of the proof; do not move essential details there and then fail to deliver it.

## 7. Files, journal requirements, and delivery

Reuse existing source files, macros, and bibliography, minimizing unrelated formatting changes. If no journal is specified, first complete a professional manuscript. If a target is specified, consult its current official instructions and a few recent articles in the same area to establish subject fit, length, article type, and technical requirements. Classic typography does not establish today's rules.

Scale the delivery to the manuscript: provide the full text, an explanation of the contribution, and a readiness assessment. List substantive changes only: reorganization of sections or theorems, local proof additions, scope adjustments, removal of overstatements, and missing sources or proofs. Writing can be complete while mathematical evidence remains incomplete; the deliverable is then an author draft with explicit outstanding issues. Proof checking also does not establish sufficient significance for a particular journal. Give concrete comparative reasons and leave room for editorial judgment.
