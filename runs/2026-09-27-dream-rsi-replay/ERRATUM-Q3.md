# ERRATUM to `Q3.md` — part of the criterion in force, together with `Q3.md`

**Issued by**: the lead, 2026-09-27T15:3x. **Criterion in force**: `Q3.md`
(sha256 `5ef8eb8623e82c504b75d1551d04fecf187425f82c5bbf8f0f124e817b2879cf`) **plus this erratum**
(sha256 pinned in `STATE` and in `lead/RECON.sha256`).

## 1. The defect, measured

`Q3.md` line 182–183 reads, verbatim:

    (not involved here) — so: each tooth must be shown to FAIL on the weakened input and to be QUIET on the
    At minimum: the thin-declaration tooth (K3), the **unscored-node** tooth (K3'), the

**The sentence is truncated.** `Q2.md` read `…and to be QUIET on the` / `true one.** At minimum: …`; in
`Q3.md` the words `true one.**` are gone, so K9's tooth condition states only its **first half**. Found by
the independent attacker (`A.md` sha16 `0b5bfa9ad46d42e8`, §D11), verified by the lead with
`sed -n '181,184p' Q3.md`.

**The restored text is**: *each tooth must be shown to FAIL on the weakened input and to be QUIET on the
**true one**.* Nothing else in K9 changes.

## 2. The cause, which is the lead's

`Q3.md` was built by `lead/make-q3.py`, which asserts that each repair's search pattern matches exactly
once and refuses to write otherwise — that guard worked, and it refused three times. The truncation came
from the **last** of those three corrections: the lead patched the script's **search** pattern to include
the words `true one.**`, while the **replacement** for that repair begins at `At minimum:` — so the matched
span, which contained `true one.**`, was replaced by text that no longer contained it. **The lead edited
the wrong element of the pair, and then read the build script's summary line rather than the built file.**

## 3. The false verdict this would have produced

K9 exists to stop a tooth that cannot discriminate. With its second half unstated, a tooth that **fires on
the weakened input and also fires on the true input** — i.e. one that fires on everything — satisfies K9 as
written. The false verdict is therefore *"the teeth bite"*, on a suite in which no tooth distinguishes the
defect from the thing it is supposed to be testing. That is the same failure mode the criterion's own §5
names, one level down.

## 4. The rule this re-teaches, recorded because it is now the second time

The lead wrote into `STATE` — in this very unit, one pass earlier — that *a text written by a tool is read
back before it is trusted* (instrument error `L-A3`, an unquoted heredoc that ate three backticked words),
and then **did not read back the file that the next tool wrote**. The rule is therefore restated in the
form that would have caught it: **after any script-built amendment, every amended sentence is printed and
read, not the script's summary of what it replaced.** `lead/lead-verify-q3.py` exists for exactly this and
its output is filed beside this erratum.

## 5. Standing

`Q3.md` is **not edited**: it is the text a dispatch was made against, and it stays on disk as that record.
Every clause of `Q3.md` stands as written, with K9 read as restored by §1 of this erratum. Verdicts filed
against `Q3.md` remain valid against `Q3.md`, and any verdict that turns on K9's second half must say
whether it was filed before or after this erratum.
