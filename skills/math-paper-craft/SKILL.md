---
name: math-paper-craft
description: >-
  Turn existing mathematical results, proofs, notes, or a rough manuscript into a coherent research article aimed at a leading mathematics journal. Establish the precise contribution, reorganize proofs, and produce manuscript text with traceable claims and an honest readiness assessment. Use for substantial mathematical paper development or restructuring; not for proofreading alone, inventing new results, or guaranteeing acceptance.
---

# From Existing Mathematical Results to a Research Article

Deliver a complete article that is readable, checkable, and explicit about its contribution, aiming for the standards of the intended journal. Writing alone cannot establish originality, mathematical importance, or acceptance. Present substantial results with the precision and emphasis they deserve.

The supporting analysis draws on 20 representative classic papers and eight groups of public writing resources. This is a purposive case sample, not an authoritative ranking of the 20 greatest papers or a statistical study of acceptance rates.

## Read references as needed

- For manuscript development, read [editorial-workflow.md](references/editorial-workflow.md).
- To choose an architecture or inspect its evidence, read the two to four closest cases in [corpus.md](references/corpus.md); do not reload all 20 routinely.
- For editorial tradeoffs, read [writing-advice.md](references/writing-advice.md), including disagreements among the recommendations.
- Before delivery, read [review-rubric.md](references/review-rubric.md).
- For a concrete demonstration, read [worked-example.md](references/worked-example.md). Its teaching example must not be presented as new research.

## Start with the available material

Read the supplied results, proofs, drafts, and references, following project instructions. Establish the supported scope, intended readers, and target journal. Infer what the context already supplies instead of asking again. If no journal is specified, develop a professional research article for the field first. Use English for the manuscript and accompanying materials unless the user explicitly requests another language.

A request to turn results into an article requires actual manuscript text or source files, beyond advice, scores, or an outline. Identify missing evidence and complete the parts that do not depend on it. If no results or proofs have been supplied at all, identify the minimum necessary input without inventing a paper.

## Preserve the mathematical contract

1. **Record the results first.** For each main result, record a stable ID, original location, exact assumptions and conclusion, proof location, dependencies, and evidence status. Distinguish results proved here, external established results, conditional results, conjectures, and finite computations. A short table is enough for a small paper; do not impose a new management system.
2. **Compare the same proposition before and after editing.** Check quantifier order, parameter ranges, regularity, compactness or completeness, coefficient fields, equivalence relations, naturality or compatibility, effectiveness, and constant dependence. Explain any reformulation. If a proof requires additional hypotheses, identify the change and propagate it to the abstract, introduction, and applications. Never silently strengthen or narrow the result.
3. **Give substantive assertions a source.** Point to a proof in the manuscript, an exact external result, or an explicit statement that the assertion is unproved. Do not invent references, theorem numbers, computations, or review outcomes. An exposition check is not proof verification; successful compilation establishes only successful compilation.
4. **Keep gaps visible.** Supply clear local deductions from existing arguments and record substantive additions. Isolate gaps requiring new ideas. Continue the editorial work without concealing a load-bearing gap behind “standard,” “obvious,” or an appendix, and without starting an unrequested research program.

## Develop the manuscript

### 1. Identify a contribution worth remembering

State accurately, in one or two sentences, the problem, the closest known boundary, what the paper adds, and the mechanism that makes the advance possible. If there are two independent lines, develop readable organizations for each before deciding whether to combine or separate them according to dependencies and the user's goal. A claim of unification requires an actual common mechanism.

Build a compact comparison of prior work, the present result, and its costs or limitations. Check the closest primary sources in the versions actually used, comparing assumptions, conclusions, and methods. Disclose limited search coverage; failure to find a result does not establish priority. Distinguish new theorems, new proofs, equivalent reformulations, direct corollaries, explicit calculations, and exposition, with accurate attribution.

### 2. Organize the mathematics before the sections

Work backward from the main theorem through its proof dependencies and locate the bottleneck. Package independent technical components as usable propositions. Give an accurate proof roadmap before the details, with a destination for every step. Arrange sections by their role in the argument, rather than by the order of discovery.

Choose an architecture appropriate to the results: a short argument driven by one mechanism; successive obstacles in a long proof; a framework and applications; a new tool with consequences in another field; or a counterexample or impossibility result. Classic papers offer models, not fixed chapter counts, lengths, or permissions to imitate historical omissions. Explain the central new mechanism. Routine calculations may move to an appendix, provided the proof remains complete and available.

### 3. Write the same article at four levels of detail

- **Title:** Identify the object and substantive contribution. Avoid empty titles and unsupported breakthrough claims.
- **Abstract:** Select the relevant problem, exact result, key mechanism, and important consequence. Retain restrictions that determine the result's strength. Usually make it self-contained; follow the journal rather than a universal word-count formula.
- **Introduction:** Give neighboring specialists the motivation, known boundary, advance, accurate results, and proof idea. When definitions are too heavy, offer a faithful overview or an accessible corollary and point explicitly to the full theorem. A restricted result must not become an unrestricted slogan.
- **Body:** Supply complete objects, statements, and proofs. Explain the purpose of important definitions. Where abstraction is difficult, use a minimal example to build a mental model and explain the bridge to the general case.

These are progressively fuller presentations of the same mathematics. Every advance in the abstract must lead to a theorem and its proof; the introduction should give the paper's central results appropriate prominence.

### 3b. Make the prose cohere and cite every used result

Cohesion is part of correctness, not decoration. Write section openings as the next step of the mathematical argument, not as a table of contents. Avoid announcement-style framing ("the answer has two layers", "we state the answer first", "three points deserve emphasis", "five constructions carry the proof") and itemized lists that merely name the sections; if a roadmap is useful, weave it into a paragraph whose sentences state mathematical dependencies. A reader should feel the proof move, not hear the author present it.

Before delivery, build a result-to-citation table: for every external theorem, classification, computation, or standard input actually used, record the exact statement, its scope (hypotheses, characteristic, finiteness), the place of use, and the citation with theorem or page number. Cite at the first substantive use, and keep the citation's scope identical to the cited theorem's scope (a classification of "simple modules with finite-dimensional weight spaces" is not a classification of all irreducible representations). Verify that every bibliography entry is cited, that every citation key is defined, and that a journal version and an arXiv locator do not disagree about theorem numbering; if only the preprint was checked, say so. Correcting a citation locator inside a theorem, lemma, remark, or equation environment changes an environment body: treat it as a statement-contract change and re-run the preservation check rather than hiding it in a prose pass.

### 4. Make proofs followable and reusable

Begin important proofs with the objective and difficulty. Split lemmas to reduce working-memory demands. Explain where hypotheses enter, what estimates control, which constants depend on which parameters, when parameters are chosen, and why compactness arguments or limit interchanges apply. Supply the actual constructions and directions needed for commutative diagrams, natural maps, classifications, sharpness, uniqueness, and equivalences.

Use consistent notation and conventions, defining objects before formal use. Retain useful, explained repetition. Examples clarify scope; boundary examples explain restrictions. Replace unproved claims of optimality with the range actually established. Do not fabricate counterexamples or applications to improve the story.

### 5. Review the actual final manuscript

Use [review-rubric.md](references/review-rubric.md) to assess statement fidelity, proof closure, literature and contribution, readability, and file requirements separately. When available and useful, arrange an independent reading of the central claims and bridges against the original material, and state its scope. Otherwise report self-review as self-review.

For LaTeX, work within the existing project, compile the final version, and inspect references, overflow, and layout. If compilation is unavailable, preserve the source and say what was not run. Use the environment's project-creation tools when creating a new LaTeX project, if provided; a single prose suggestion does not require a new project. Check current official journal requirements for format, length, supplementary materials, and disclosures when adapting to a specific journal.

## Deliver and assess readiness

Deliver the rewritten manuscript, a short account of substantive changes, and a readiness assessment tied to that version. For a large project, retain a result inventory and literature comparison; for a small paper, include them in the accompanying note. Respect the user's directory structure rather than imposing this skill's own layout. Keep internal logs and audit labels out of the article itself.

Report **writing and organization, mathematical review, literature and originality positioning, and journal fit** separately as completed, partly completed, or not checked, with evidence or missing items. Call a version ready for submission only within the scope of checks actually completed and with no known blocking issue. Explain significance and fit with reasons and uncertainty, not an aggregate score, acceptance probability, or an unsupported “fully top-journal-ready” label.

If a main result still has a gap, deliver a usable author draft with its conditions and gaps explicit. Continue all supported editorial work. Do not submit, publish, or contact editors or other authors without explicit authorization.
