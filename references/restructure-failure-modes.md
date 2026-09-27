# The five measured failure modes of a restructure

Moved verbatim out of `SKILL.md` on 2026-09-27, when the pointer was over its
130-line budget in `scripts/check_docs.py`. Nothing was deleted: `SKILL.md` keeps the
one-line rule and points here, and this file holds exactly the lines that left it.
The full narrative, with each defect's false verdict, is `references/pitfalls.md`.

## 5. The five measured failure modes of a restructure

All five were hit in a single afternoon. Each one compiles and reports success while the artefact is
broken.

1. **Nested `mv`.** `mkdir -p lean; mv verification-repo lean` does **not** rename — it moves the
   directory *inside* `lean/`, giving `lean/verification-repo/`. Use `mkdir` and move the **contents**,
   or test whether the destination exists first. Symptom: paths one level deeper than expected.
2. **Hardcoded generator paths.** Scripts assemble paths from components, e.g. `PROJ / "workspaces" / name`.
   **Renaming a directory breaks them at run time, not at compile time**, and grepping for the literal
   path finds nothing. Grep for the **component**, not the path.
3. **A generated inter-file artefact is a forward dependency, not a leftover.** A `.aux` snapshot that
   another document cross-references (`xr` / `\externaldocument`) is generated *and* required. A blanket
   `*.aux` sweep destroys the cross-references while **every individual compile still reports success** —
   it surfaces only as hundreds of `Reference ... undefined`. Regenerate via the generator's own entry
   point (`sh build.sh`), never by hand.
4. **An orphaned state file.** A liveness beacon, a lock, a cache may live inside a folder being emptied.
   Re-point it *before* emptying, or the keep-alive dies silently reporting `NO-BEACON`.
5. **Renamed label and prose paths.** If an identifier appears in `\label`, `\ref` or prose, renaming it
   breaks every reference to it — 452 undefined references in one case here. Grep the **rendered**
   artefact afterwards.

**A restructure is not finished until every product is rebuilt and its numbers re-printed:**

    pages / LaTeX errors / undefined references      (per paper, two passes of pdflatex)

The same numbers coming back is the acceptance test. A restructure that "looks right" and was not
rebuilt has verified nothing.
