
# Shared checkpoint, 2026-09-07: research execution is paused

What the user asked for: pause the research experiments at a resumable checkpoint, tidy up the
institution-replaceable modules, and first upload to a private GitHub and invite the existing
collaborator Leo.

Done: 90 same-pool reranking rows each for 7B and 14B; nDCG@8 of 0.800956 / 0.855641 (same-pool dense
0.704035), median reranking time 9.36 / 23.42 seconds. All of it is on the development set and is not a
confirmation of problem-solving capability.

The new generator is wired to real retrieval / routing / local reranking / generation, with a unified
budget, checkpoint verification, failure classification and staged timing. All five arms of the
512-output-token smoke test truncated, and the raw evidence was kept; an independent 2048 unified-budget
batch also completed 5/5: K0/K1/K2 finished normally, K2-D and the reranking arm truncated. Both batches
were sealed and passed a zero-new-request recovery check. Finishing normally is not the same as being
mathematically correct -- nothing was scored and no effectiveness comparison was made.

There is no leftover generation session for this project; per the user's request the research model calls
and source collection are paused pending resumption. The pause is not to be recorded as a scientific
success or as the Goal being met.

The shared source code has 10 synthetic test modules with 118 items: 117 pass, 1 is skipped for Windows
symlink permissions (a reparse-branch simulation covers it separately). An independent export copy
containing only the shared files passes too. The first export test exposed a dependency on the old
scorer, which has been changed to "the complete local workspace hard-stops on the old entry point; the
shared copy explicitly excludes it". The scoring-format fixtures are likewise decoupled from the old
private entry points.

The safe blind packet and the judging code, and the local bridge from generation to the blind packet,
are implemented. Real reference-free review calibration, filling in the statistics/ML/computing domains,
confirming new question families, the real E0, and the NUU deployment all remain undone.

SUSTech gained a separate empty-state profile and configuration-isolation tests; none of its scholars,
domains or cards have been collected, and no claim is made that its actual mathematical coverage has
been adapted.

The research pause stands. The user then granted an additional approval to share real material privately,
recorded as P0299/DR-0143: the source tree still contains no real questions, gold or corpora, and the
listed data packages are provided through a separate private Release; the tests still use synthetic data
only. See [private material](PRIVATE_DATA_RELEASE.md). Model weights and credentials have not been
uploaded, and the filtered corpus is not the complete historical input -- this delivery must not be
described as the whole experiment being reproducible in one command.
