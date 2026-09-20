# CHANGELOG -- changes to the workflow layer

One line per change, appended by whoever landed it: the retrospective that proposed it, or
the weekly maintenance job. **A change with no line here did not happen.**

The format is the one this repository uses everywhere: not "the gate check was improved"
but *what changed*, and *the false verdict the old behaviour would have produced*. The
second half is what makes an entry usable a year later; the first half alone is a diff
summary.

Newest first.

| date | version | run that demonstrated it | what changed | the false verdict the old behaviour produced |
|---|---|---|---|---|
| 2026-09-20 | 3.0.0 | -- (architecture, no run) | the workflow moved into one shared workspace; `SKILL.md` became a pointer; the ledger, the retrospective and the weekly review were added | the skill existed as a full copy per agent, so a workflow update reached whichever copy that agent happened to load; that is how five releases of a guard stayed invisible to the runs that needed it |
