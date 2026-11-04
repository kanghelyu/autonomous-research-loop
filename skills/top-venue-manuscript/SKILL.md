---
name: top-venue-manuscript
description: >-
  Turn an already-established body of results into a manuscript that meets the
  standards of a top general-interest or top specialist journal: build the claim
  hierarchy, state the main results first, fix the notation ledger, rewrite the
  front matter and section framing, add the apparatus a refereed paper needs
  (keywords, MSC, examples, questions, verification appendix), and verify that
  the verified mathematics was not altered. Use when the mathematics is done and
  only the article is missing. Do not use to invent results, to repair a proof,
  or to perform line-level copyediting (use proofread-math for that).
---

# Top-venue manuscript

The work of this skill is **architecture and register**, not mathematics. The
input is a result already proved (and, where applicable, already checked); the
output is a paper whose reader can find the theorem, trust it, and see why it
matters. Nothing in the pipeline is allowed to change a proved statement.

Read `references/corpus.md` for the twenty papers and ten published accounts the
features are extracted from, and `references/top-venue-checklist.md` for the
measurable gates.

## When to use

* The results are in hand (a draft, a proof repository, a formalisation) and the
  goal is a submission to a strong journal.
* A draft exists but reads as a research note, an internal report, or a sequence
  of lemmas without a thesis.
* A verified core must be presented alongside an honest, bounded statement of
  what is and is not verified.

## When not to use

* The mathematics is incomplete: use a proof skill instead. A rewrite cannot
  supply a missing hypothesis.
* The task is LaTeX hygiene only: use `proofread-math`.
* The task is to insert one validated result into an existing paper: use
  `manuscript-integrate`.

## Inputs to establish before touching the file

1. **The authoritative source** of the mathematics (the draft, and the proofs or
   the formalisation it rests on), with its current hash.
2. **The claim inventory**: every theorem-like statement, its status (proved /
   checked on a finite range / formalised / assumed), and its evidence pointer.
3. **The target venue** and its constraints: length, abstract limit, structure,
   reference style, whether formalisation appendices are acceptable.
4. **The build command** for the manuscript and the current baseline
   (page count, warnings, undefined references).

If the author is unknown, use an explicitly flagged placeholder
(`% TODO(author)`) — never invent an author, an affiliation, or an
acknowledgement.

## The eleven passes

Each pass has an output. Do not start a pass before the previous one has an
output; the failures this prevents are architectural, not lexical.

### P1 — One-sentence thesis

Write the paper's claim as one sentence with a subject, a verb and an object.
Test: does the sentence name the object and the achievement? Does it survive
being read alone? This sentence becomes the abstract's second sentence and the
introduction's first paragraph.

### P2 — Claim hierarchy

Sort every theorem-like statement into A (title-worthy), B (engines the A-theorems
rest on), C (facts). Rules:

* Only A-theorems are stated in the abstract.
* The introduction states A and the B-theorems they consume.
* Every C-fact must be referenced by the spine; an unreferenced lemma is cut or
  demoted to a remark (checklist C2).

### P3 — Architecture

Fix the section order from the spine, not from the order in which the results
were proved. Typical top-venue order: setting and main results; the engine; the
main theorem(s); the consequences; examples and questions; technical appendices.
Renumber nothing that is already referenced elsewhere; prefer labels over
numbers in your own working notes.

### P4 — Front matter

* **Title**: three candidates; choose the one that names the object and the
  achievement without a subtitle chain. Prefer "X for Y: classification and Z"
  to "On some aspects of X".
* **Abstract**: five moves in at most 200 words — object, gap, results (in paper
  order), method, consequence. No undefined symbol in the first two sentences.
* **Keywords**: five to eight, from the paper's own vocabulary.
* **MSC 2020**: two to four codes, primary first.
* **Introduction**: object and notation; the gap as a theorem-level statement
  about the cited work; the main results; the method in at most three sentences;
  organisation. One paragraph of literature at most, citing theorems.

### P5 — Notation ledger

One place (a paragraph or a short table) where every symbol is defined once.
Rules: no symbol for two objects; no object with two symbols; local notation is
introduced and released; notation that survives a section boundary enters the
ledger. Then run an automated drift check: list every math-mode identifier and
count its definitions.

### P6 — Statement polish

For every A- and B-theorem: hypotheses first, conclusion second; quantifier order
explicit; no dependence on the previous page's notation without a pointer; each
statement readable standalone. Multi-clause theorems are split by paragraphs
inside one environment, not by retyping (splitting a statement is a mathematical
edit: declare it).

### P7 — Proof packaging

Name the steps; state a lemma before its first use; every "it is easy to see" or
"standard" carries a pointer to the exact statement used. Long proofs get a
prose plan at their head (the Wiles move). Do not retype a proof to make it
prettier: a proof is the paper's scientific content.

### P8 — Apparatus

* Examples: at least one non-vacuity example per A-theorem (checklist B8).
* Remarks: at most one per section on average, each carrying a claim; delete
  remarks that apologise.
* Questions: a short final section with the questions the paper leaves open,
  phrased so that each has a yes/no answer.
* Verification appendix: see the rule below.

### P9 — The evidence rule (formalisation and computation)

Three statuses, never conflated:

1. **Proved in text** — a proof is present.
2. **Checked on a finite range** — state the range, the arithmetic, and that it
   is not a proof.
3. **Formalised** — name the declaration, the toolchain version, the axiom basis,
   and the *exact scope* (which hypotheses are instantiated, which are not).

Internal process language (lane ids, script names, "the loop", "we ran") never
appears in the manuscript. It becomes either a reproducibility paragraph or an
appendix table. A formalisation appendix that overstates its scope is worse than
no appendix.

### P10 — Verification passes

Run, in order: compile twice; reference/citation audit; environment-count diff
against the verified draft; preservation hash of theorem and proof bodies; the
read-aloud pass on the abstract and introduction; the rejection test (write the
three strongest referee objections and answer them in the text or in the
questions section).

### P11 — Freeze and receipt

Record: the pre-edit hash, the post-edit hash, the list of environments whose
bodies changed (expected: none of type theorem/lemma/proposition/corollary/proof
unless declared), the compile log summary, and the checklist with every gate
marked. A rewrite without this receipt is unverifiable.

## Hard rules

1. **Never retype a proved statement to improve its style.** If a statement must
   change, the change is a mathematical edit: declare it, re-verify it, and say
   so in the receipt.
2. **Never retype a proof body.** Compress by moving material to remarks or
   appendices, never by rewriting the argument.
3. **One thesis, stated once per level.** The main theorem may appear in the
   abstract, the introduction, and its own section — three times, each adding
   information.
4. **No internal vocabulary.** If a sentence would not survive a reader who has
   never seen the project's files, rewrite it.
5. **Every hypothesis is either used or deleted.** An unused hypothesis in a main
   theorem is a referee's first catch.
6. **The appendix states scope, not hope.** "Verified at the slice (m,n)=(0,1);
   the general case is not formalised" is publishable; "formalised" without a
   scope is not.
7. **Compilation is a gate, not a result.** A clean build proves the LaTeX, not
   the mathematics.
8. **The receipt is part of the deliverable.**

## Anti-patterns this skill exists to remove

* The research-note opening: "The purpose of this note is to state and prove...".
* A verification-status paragraph written in the voice of an internal log.
* Lemmas that no theorem uses.
* A theorem whose statement requires the previous page.
* A literature paragraph that cites papers instead of theorems.
* Remarks that apologise for the paper ("we do not address..." repeated).
* An abstract that lists methods before results.
* A title that names the area rather than the theorem.

## Applying the skill

`references/corpus.md` gives the evidence behind each rule. A worked application
is recorded with the campaign it was written for: a mathematical physics paper
(`paper.tex`), where the passes above produced a new front
matter, a notation paragraph, section roadmaps, a questions section, a
verification appendix bounded to the slice `(m,n)=(0,1)`, and a preservation
receipt showing that every theorem and proof body is byte-identical to the
verified draft.
