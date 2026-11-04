# Top-venue checklist

Every item is decidable by reading the draft or by running a command. Mark each
`pass`, `fail`, or `n/a`; a `fail` on a **gate** blocks the hand-off.

## A. Front matter

| # | check | gate |
|---|---|---|
| A1 | Title states the object and the achievement; a reader of the title alone can say what the paper proves | yes |
| A2 | Abstract is at most 200 words for a paper under 40 pages, 250 above | yes |
| A3 | The abstract's first two sentences contain no undefined symbol | yes |
| A4 | The abstract states the results in the order they appear in the paper | yes |
| A5 | Abstract contains at most one sentence of history | yes |
| A6 | Keywords and MSC 2020 codes are present and consistent with the subject | yes |
| A7 | Author block, affiliation and acknowledgements are real (no placeholders left unflagged) | yes |

## B. Introduction

| # | check | gate |
|---|---|---|
| B1 | Paragraph 1 sets the object in one sentence and fixes notation used later | yes |
| B2 | The gap relative to the cited literature is stated as a theorem-level statement, not an opinion | yes |
| B3 | Every main theorem of the paper is stated or unambiguously named in the introduction | yes |
| B4 | A "method" paragraph explains the engine in three sentences or fewer | yes |
| B5 | An "organisation" paragraph maps sections to results | yes |
| B6 | At most one paragraph of literature survey, and it cites theorems, not whole papers | yes |
| B7 | No internal process language (lane ids, tool names, "we ran", "the script") | yes |
| B8 | The class of objects is shown non-empty (example or explicit argument) | yes |

## C. Body architecture

| # | check | gate |
|---|---|---|
| C1 | Every section opens with a roadmap of at most five sentences | no |
| C2 | Every lemma is referenced by the spine (search each label's `\ref` count) | yes |
| C3 | No theorem is stated after its first use | yes |
| C4 | Definitions precede first use; the notation ledger exists | yes |
| C5 | Every main theorem has a proof or an explicit pointer to where it is proved | yes |
| C6 | Remarks are at most one per section on average and each carries a claim | no |
| C7 | Hypotheses are separated from conclusions in multi-clause statements | yes |
| C8 | No statement depends on the previous page's notation without a pointer | yes |

## D. Evidence and honesty

| # | check | gate |
|---|---|---|
| D1 | Each main theorem's evidence status is one of: proved in text / computationally checked on a stated finite range / formalised with a declared scope | yes |
| D2 | Every formalisation claim names the declaration and the axiom basis | yes |
| D3 | No claim of a general theorem is supported only by a finite-range check | yes |
| D4 | Every cited result is cited by number (theorem/lemma), not by paper | yes |
| D5 | Any external theorem whose hypotheses are not checked is marked as an assumption | yes |

## E. Compilation and cross-references

| # | check | command |
|---|---|---|
| E1 | The document compiles with zero errors | `pdflatex -interaction=nonstopmode -halt-on-error file.tex` (twice) |
| E2 | Zero undefined references and zero undefined citations | `grep -c "LaTeX Warning: Reference\|Citation .* undefined" file.log` |
| E3 | Overfull boxes above 5 pt are counted and justified | `grep "Overfull" file.log` |
| E4 | Page count is within the venue's limit | read the log |
| E5 | Number of theorem-like environments is unchanged from the verified draft (or the change is listed) | extraction diff |

## F. Preservation of verified mathematics

| # | check | gate |
|---|---|---|
| F1 | The bodies of all theorem/lemma/proposition/corollary environments hash identically before and after the rewrite | yes |
| F2 | The bodies of all proof environments hash identically | yes |
| F3 | Every deviation from F1/F2 is listed in the change log with its reason and re-check | yes |
| F4 | Labels are unchanged unless the change log says otherwise | yes |

## G. The rejection test

Write the three strongest objections a referee would raise, then for each one:

| # | check | gate |
|---|---|---|
| G1 | The objection is answered in the text, or listed in an explicit limitations/questions section | yes |
| G2 | No answer consists of "this is standard" without a pointer | yes |
| G3 | The sharpness of each main hypothesis is discussed (can it be weakened?) | no |
