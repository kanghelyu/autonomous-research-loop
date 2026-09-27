# ERRATUM to `Q3.md` — §3's boundary sentence carries a number in the wrong unit

**Issued by**: the lead, 2026-09-27T16:4x. **Criterion in force**: `Q3.md`
(`5ef8eb8623e82c504b75d1551d04fecf187425f82c5bbf8f0f124e817b2879cf`) together with
`ERRATUM-Q3.md` and **this** erratum (sha pinned in `STATE` and `lead/RECON.sha256`).

## 1. The defect, measured

`Q3.md` §3 (Boundaries) reads:

    the pool here is **372 trees of ≤ 31 nodes** against their hundreds of thousands of
    propose-evaluate cycles

**`≤ 31` is false.** Measured by the lead, node counts per reconstructed tree over all 382 run
directories (rows in the three sources + the root, which is the tree's own definition):

    largest : 43  ar-run-masa-certificate-attack
              42  ar-run-masa-at-risk-claim-rescreen
              39  ar-run-masa-companion-d-selfcontained
              37  ar-run-masa-hook-per-operator-identity
              35  ar-run-masa-claim-param-name-audit
              35  ar-run-masa-region-outside-obstruction
              32  ar-run-masa-class-forcing-audit
    trees with more than 31 nodes : **7**   (named above, as a member set)
    max = 43,  min = 1

**The correct sentence is**: *the pool here is **372 trees of ≤ 43 nodes**, seven of which exceed 31
nodes, against their hundreds of thousands of propose–evaluate cycles.* The point of the sentence — that
the engine's magnitudes are not comparable to the paper's — is unaffected and in fact sharpened.

## 2. The cause, which is the lead's, and it is a unit error

`31` came from the lead's own first instrument, whose line 52 reads *"the real pool's per-tree
**attempt** counts run from 1 to 31"* — an **attempt** count. The lead wrote that number into a sentence
about **node** counts. The two quantities differ by the dispatch and claim rows, which is why the largest
tree is 43 and not 31. Nothing else in the criterion uses that number.

## 3. The false verdict

A reader — and this has already happened twice, in `R.md` and in `references/replay.md`, where the same
sentence was copied with **`382`** substituted for the pool's `372` — takes the scale claim to mean
*"the largest tree in the engine has ≤ 31 nodes"* and *"the pool is the whole corpus"*. Both are wrong:
the largest tree has 43 nodes and the pool is 372 of 382. The sentence's purpose (refusing a comparison
of magnitudes) survives, but it hands the reader two numbers that will be reused as facts.

## 4. The rule this re-teaches, recorded because it is now the third instance in one unit

`L-A8` was a **byte** count compared against a **character** budget; this is an **attempt** count written
into a **node** sentence; and the same class produced a truncated-sample-as-total (`L-A10`). **A count is
only meaningful with its unit, and a number is only meaningful with the class it counts.** The lead's
instruments print their own units; the prose around them did not, and nothing compared the two — the same
shape as `K4-ALG`, where the instrument was right and the sentence about it was wrong.

## 5. Standing

`Q3.md` is **not edited**; it remains the text a dispatch was made against. Every clause stands as
written, with its §3 sentence read as corrected by §1 above. Verdicts already filed against `Q3.md`
remain valid; the only one that touches this number is the attacker's §9 item (v), which is correct and is
the reason this erratum exists.
