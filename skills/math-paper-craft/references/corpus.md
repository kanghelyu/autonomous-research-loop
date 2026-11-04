# Twenty Representative Papers in Modern Mathematics: Structural Evidence

Checked: 2026-10-29. The selection covers classic works from 1955–2017 across geometry and topology, algebra and number theory, logic, analysis, combinatorics, and probability. It includes short papers, long technical papers, foundational frameworks, announcements, and preprints. Selection was based on conceptual or methodological influence, representation of different argument structures, and access to primary texts. It is neither an agreed ranking nor a comprehensive survey of modern mathematics.

Method: for each paper, the introduction, main-result interface, proof route or principal modules, and the location where those modules are assembled were read. Four kinds of observations were recorded: problem positioning, theorem interface, proof architecture, and reader navigation. The structural analysis is limited to the portions read; it does not claim line-by-line verification of all twenty proofs. Each card includes a transferable editing action and a caution against mechanical imitation. Short announcements can inform the analysis of statements and division of responsibilities; they cannot certify a model of complete proof exposition.

Sources are principally published papers, author manuscripts, or original texts preserved by universities. P16 uses the formally published Russian translation, with analysis limited to structure. Only the first published installment was read for P10. P13 uses the author's 2011 preprint, with the 2012 publication details listed separately. P07 is pinned to arXiv v1, and its anomalous recompilation date is disclosed. Full texts are not redistributed; the descriptions below are original summaries. Page references follow the version identified in each card, without conflating PDF pages and printed pages.

## Sample index

| ID | Author and year | Genre or version read | Most transferable structural action |
|---|---|---|---|
| P01 | Milnor 1956 | Published short paper | Bring construction and distinction together |
| P02 | Nash 1956 | Published long paper | Give technical modules reusable interfaces |
| P03 | Atiyah–Singer 1968 | Published paper, Part I | Old proof obstacle → structural change → scope for generalization |
| P04 | Jones 1985 | Short Bulletin paper | Establish an invariant's well-definedness, computability, and distinguishing power |
| P05 | Gromov 1985 | Published version on author's website | Show a model and a use before developing the machinery |
| P06 | Yau 1977 | Two-page announcement | Translate precisely between geometry and equations |
| P07 | Perelman 2002 | arXiv v1 preprint | Connect a new monotone quantity to an existing obstacle |
| P08 | Serre 1955 | Scan of published paper | Provide a dictionary between frameworks and delimit applications |
| P09 | Deligne 1974 | Published paper | Reduce the main theorem to the crucial lemma |
| P10 | Grothendieck 1957 | First published installment | Distinguish contents, applications, and material not covered |
| P11 | Wiles 1995 | Scan of published paper | Technical theorem → field-specific result → famous corollary |
| P12 | Bhargava 2004 | Published paper, Part I | Give an explicit prototype before the unifying explanation |
| P13 | Scholze 2011/2012 | Author's 2011 preprint | Separate intuition, precise interfaces, and restricted applications |
| P14 | Viazovska 2017 | Published paper | List the conditions a constructed certificate must satisfy |
| P15 | Cohen 1963 | First announcement | Explain a definition's purpose in advance and identify the sequel's role |
| P16 | De Giorgi 1957/1960 | Formally published Russian translation | Core estimates → reusable tool → variational application |
| P17 | Fefferman 1971 | Published short paper | First explain how the difficult lemma finishes the main theorem |
| P18 | Green–Tao 2008 | Published long paper | Separate the general transference mechanism from arithmetic input |
| P19 | Maynard 2015 | Published paper | Separate numerical bounds, general results, and conditional results |
| P20 | Duminil-Copin–Smirnov 2012 | Published paper | Local identity → global relation → bounds in both directions |

## Cross-case synthesis: from observations to skill actions

The following is a synthesis from this analysis, not a set of rules unanimously proposed by the authors. It does not establish that these actions cause acceptance. The table gives traceable examples rather than unmeasured frequencies or statistical weights.

| Feature | Examples in the papers | Related writing advice | Skill action or acceptance check |
|---|---|---|---|
| State the actual advance concretely | P02, P03, P19 | W02, W07, W08 | Compare prior work, the present result, and its costs; do not substitute empty praise |
| Make the main result identifiable early | P01, P11, P18 | W04, W05 | Give a faithful result interface in the introduction; a technical version may follow later with an explicit pointer |
| Turn the bottleneck into a locatable proposition | P02, P09, P17, P19 | W02, W05 | First show how the main theorem follows from the interface propositions |
| Organize by logical level rather than discovery chronology | P03, P10, P18 | W01, W02 | Let dependencies determine the sections; state each section's output and use |
| Give abstraction a concrete entry point | P05, P12, P13 | W03, W08 | Use a minimal example or representative corollary without replacing the general proof by a special case |
| Supply an exact bridge to each application | P06, P08, P11 | W02, W05 | Give conditions and citations separately for technical theorems, field-specific conclusions, and applications |
| Make new objects usable | P04, P12, P14, P20 | W04, W06 | Make well-definedness, computation or criteria, and the intended use easy to locate |
| Clearly distinguish existing work from new contributions | P09, P11, P18 | W02, W07, W08 | Identify attribution, citation locators, and responsibilities across companion papers |
| Disclose limitations and unfinished parts | P02, P07, P10, P13, P15 | W01, W02 | Preserve hypotheses and evidence status during editing |
| Support exact values and sharpness in both directions | P14, P20 | W05 | List the upper bound, lower bound, signs, and equality conditions completely |
| Use navigation to explain logic rather than repeat a contents list | P01, P02, P05, P11 | W02, W06 | Explain why each section appears and how it is used |
| Do not substitute genre conventions for proof completeness | P04, P06, P07, P15 | W01, W05, W07 | Borrow exposition from announcements and sketches; check dependency closure for a complete manuscript |

W identifiers refer to [Public Writing Advice](writing-advice.md). These actions synthesize the sources rather than reproduce them verbatim.

## P01 — Milnor (1956): compress a major conceptual distinction into a computable criterion

- **Bibliography and version:** John Milnor, *On Manifolds Homeomorphic to the 7-Sphere*, Annals of Mathematics 64(2) (1956), 399–405; scan of the published paper. [Institutional copy of the original](https://sites.math.rutgers.edu/~feehan/teaching/math866/milnor7sphere.pdf). DOI: 10.2307/1969983.
- **Passages read:** the opening, paper roadmap, and Theorem 1 on printed p.399; §3 and Theorem 3 on pp.402–403. The institutional PDF includes a cover, so these are PDF pp.2, 5, and 6, respectively.
- **Result scope:** constructs smooth manifolds homeomorphic but not diffeomorphic to the standard 7-sphere. Theorem 3, examined here, gives sufficient conditions on parameters of a particular family of sphere bundles, rather than a complete classification of smooth structures on all 7-spheres.
- **Problem positioning:** the first sentence delivers the conclusion that a topological object can have different differentiable structures, without requiring a broad historical preamble.
- **Theorem interface:** smoothness, compactness, orientability, and integer coefficients are specified first. An invariant and sphere-bundle parameters turn failure of diffeomorphism into a testable condition.
- **Proof architecture:** §1 builds the distinguishing tool, §2 gives a criterion for being a topological sphere, and §3 puts the same family through both tests. The conclusion is first obtained by combining lemmas, with calculations supplied afterward.
- **Reader navigation:** the opening identifies each section's output and purpose, so the reader knows why each tool appears.
- **Transferable action:** separate constructing the target object and excluding its equivalence to an existing object into lemmas, then explicitly bring the two tasks together in the main theorem.
- **Do not imitate mechanically:** the compression assumes familiarity with characteristic classes, cobordism, and related tools. It does not justify omitting nonstandard bridges in a new manuscript or recasting an existence result as a complete classification.

## P02 — Nash (1956): divide a long technical proof by reusable interfaces

- **Bibliography and version:** John Nash, *The Imbedding Problem for Riemannian Manifolds*, Annals of Mathematics 63(1) (1956), 20–63; scan of the published paper. [Institutional copy of the original](https://sites.math.rutgers.edu/~feehan/teaching/math866/nash.pdf), [DOI](https://doi.org/10.2307/1969989).
- **Passages read:** “History,” “Arrangement of this paper,” and the opening of Part A on pp.20–22; the end of Part C, Theorem 2, and the opening of Part D on pp.57–59 (PDF pp.39–41).
- **Result scope:** proves isometric embedding of Riemannian manifolds under the paper's differentiability assumptions and finite-dimensional bounds. The compact-case Theorem 2 on p.59 explicitly requires 3≤k≤∞; the regularity condition must not be removed.
- **Problem positioning:** the history focuses on local versus global results, analytic versus smooth settings, and dimension restrictions, enabling point-by-point comparison of old results and new advances.
- **Theorem interface:** identifies the perturbation theorem of Part B as the core. Later parts depend on its output rather than its internal details.
- **Proof architecture:** A, smoothing operators → B, perturbation procedure → C, compact case → D, treatment of the noncompact case through the compact case. Technical tools serve explicit proof interfaces.
- **Reader navigation:** the introduction explains dependencies among the four parts. “Summary and applications” on p.59 consolidates the calculations before stating the main theorem.
- **Transferable action:** state each technical section's input, output, and the specific way the next section uses it; assemble the required conclusions before the main theorem.
- **Do not imitate mechanically:** the precise dimension bounds and four-part organization belong to this proof. They do not support a rule that every paper needs four parts. The original acknowledges room to improve bounds and regularity; new manuscripts should preserve their actual limitations.

## P03 — Atiyah–Singer (1968): describe proof innovation as a precise structural change

- **Bibliography and version:** M. F. Atiyah and I. M. Singer, *The Index of Elliptic Operators: I*, Annals of Mathematics 87(3) (1968), 484–530; scan of the published paper. [Institutional copy of the original](https://math.uchicago.edu/~shmuel/tom-readings/ASI.pdf), [journal metadata](https://annals.math.princeton.edu/1968/87-3/p05), [DOI](https://doi.org/10.2307/1970715).
- **Passages read:** Introduction and §1, “Idea of proof,” on pp.484–487; Theorem 4.6 on p.506; §6 and main Theorem 6.7 on pp.517–520.
- **Result scope:** in the paper's setting of compact manifolds and equivariance under compact Lie groups, the analytic and topological indices agree as homomorphisms from K-theory to the representation ring. This installment primarily uses a K-theoretic formulation.
- **Problem positioning:** specifies two limitations of the earlier proof: cobordism calculations are insufficiently explanatory and obstruct certain generalizations. It then explains which obstacles the new method removes.
- **Theorem interface:** first establishes axioms and uniqueness for an index function, then checks the analytic index against that interface. Theorem 6.7 reduces the statement to equality of two homomorphisms.
- **Proof architecture:** §1 gives the geometric idea; §§2–4 organize topology and uniqueness; §§5–6 supply the analytic objects; §§8–9 verify the remaining axioms.
- **Reader navigation:** the introduction identifies standard background and the sections carrying the main checks, and explains the division of work across the series.
- **Transferable action:** explain a new proof through the concrete chain “old obstacle → new structure → resulting scope for generalization”; reduce lengthy verifications to a few checkable interfaces.
- **Do not imitate mechanically:** this is a first installment; boundary problems and explicit cohomological formulas are intentionally reserved for later papers. A standalone manuscript cannot assign an essential gap in its own main conclusion to unspecified future work.

## P04 — Jones (1985): turn a construction across fields into a usable invariant

- **Bibliography and version:** Vaughan F. R. Jones, *A Polynomial Invariant for Knots via von Neumann Algebras*, Bulletin of the American Mathematical Society 12(1) (1985), 103–111; nine-page institutional copy of the published paper. [Original text](https://metaphor.ethz.ch/x/2019/fs/401-3574-61L/files/Jones_original_1985.pdf), [DOI](https://doi.org/10.1090/S0273-0979-1985-15304-2).
- **Passages read:** problem setup, algebraic relations, and Theorems 1–3 on pp.103–105; Theorem 12, computation methods, and instructions for reading the tables on pp.106–108; tables on pp.109–110.
- **Result scope:** constructs a polynomial invariant of oriented links from braid-group representations and a trace, then lists properties, computational relations, and applications. Several theorems have brief explanations and sources; this is not a model of complete proofs for every claim.
- **Problem positioning:** starts with difficulties in using the Alexander representation and Markov equivalence, then explains directly why a trace formula addresses the choice of representation.
- **Theorem interface:** first establishes or states invariance under equivalence of closed braids, then defines the link invariant and its value type, and afterward lists mirror, connected-sum, and other properties.
- **Proof architecture:** matching braid-group and algebraic relations → trace normalization → invariant → computational relations → examples and applications. Each construction layer has a usable output.
- **Reader navigation:** explains the basic meaning of finite-dimensional von Neumann algebras, gives an entry point for recursive computation, and uses a complete example to explain the tables.
- **Transferable action:** immediately after defining a new object, answer “Why is it well-defined? How is it computed? What can it distinguish?” and give at least one checkable example.
- **Do not imitate mechanically:** dense theorem lists, sketches, and contemporary conjectures are not a complete submission template. Historical conjectures and speculative statements must not be treated as currently established facts.

## P05 — Gromov (1985): show what a new language can do before developing its machinery

- **Bibliography and version:** M. Gromov, *Pseudo Holomorphic Curves in Symplectic Manifolds*, Inventiones mathematicae 82 (1985), 307–347; published-paper PDF on the author's website. [Author's copy](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/945.pdf), [author's bibliographic page](https://www.ihes.fr/~gromov/symplecticmanifolds/160/), DOI 10.1007/BF01388806. The IHES January preprint was not mixed with this version.
- **Passages read:** definitions, model examples, existence theorems, and symplectic applications in §§0.1–0.4, pp.307–313; §1, “Compactness properties”; §§2.3–2.4, including the reference back to the application in §0.3 on p.335.
- **Result scope:** develops pseudoholomorphic-curve tools and derives several symplectic-geometry results, including an obstruction to symplectically embedding a ball into a thin cylinder. Results have individual hypotheses; not every almost complex structure satisfies the same existence theorem.
- **Problem positioning:** uses familiar Riemann-surface and graph examples to enter the language of J-curves, then explains the central role of an auxiliary symplectic structure.
- **Theorem interface:** definitions such as “tamed” and “proper” appear near the statements, with pointers to later proofs.
- **Proof architecture:** §0 shows how curve existence becomes a global geometric constraint; compactness in §1 and deformation and existence theory in §2 provide support.
- **Reader navigation:** extensive references in both directions connect concepts, applications, and technical proofs.
- **Transferable action:** after introducing an abstract tool, immediately give a readable model and a result that actually uses it, followed by the proof route.
- **Do not imitate mechanically:** nested numbering, dense cross-references, and compressed technical discussion burden new readers. The transferable feature is showing the use early, not passing over difficult steps.

## P06 — Yau (1977): translate a geometric obstruction precisely into an equation and its consequences

- **Bibliography and version:** Shing-Tung Yau, *Calabi’s Conjecture and Some New Results in Algebraic Geometry*, Proceedings of the National Academy of Sciences USA 74(5) (1977), 1798–1799; two-page research announcement. [Journal archive](https://pmc.ncbi.nlm.nih.gov/articles/PMC431004/), [DOI](https://doi.org/10.1073/pnas.74.5.1798). The PMC-hosted original images of [p.1798](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d941/431004/e2151110c0fb/pnas00027-0040.png) and [p.1799](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d941/431004/8b9e9a0b7bd2/pnas00027-0041.png) were examined individually.
- **Passages read:** both pages, especially equations [1]–[4], Theorem 1, and its explicit proof-deferral notice on p.1798; applications and short proofs in Theorems 2–6.
- **Result scope:** announces a solution of Calabi's conjecture and several geometric applications. The core analytic theorem's proof is explicitly assigned to another paper. This example supports observations on statements, positioning, and application arrangement, not an assessment that the paper contains a complete proof.
- **Problem positioning:** gives the necessary condition from the first Chern class of the Ricci form and immediately asks whether it is sufficient, delimiting the research question.
- **Theorem interface:** translates the geometric prescription into a potential equation, with its integral compatibility condition, positivity requirement, and uniqueness scope.
- **Proof architecture:** geometric problem → nonlinear equation → core existence announcement → geometric applications. Short application proofs explicitly invoke Theorem 1 and existing theorems.
- **Reader navigation:** immediately after the main theorem, identifies the applications supplied here and where the central proof will appear.
- **Transferable action:** spell out the translation between a geometric statement and its analytic equation, and connect each application directly to the main theorem it uses.
- **Do not imitate mechanically:** deferred proof in an announcement is unsuitable for an article requiring a self-contained proof. Do not confuse this 1977 announcement with the 73-page complete paper of 1978, or use historical omissions to justify new gaps.

## P07 — Perelman (2002): connect the central mechanism directly to the obstacle it resolves

- **Bibliography and version:** Grisha Perelman, *The Entropy Formula for the Ricci Flow and Its Geometric Applications*, arXiv:math/0211159v1, submitted 2002-11-11; 39-page preprint. [Pinned v1 text](https://arxiv.org/pdf/math/0211159v1), [version information](https://arxiv.org/abs/math/0211159). The inspected PDF still identifies the 2002 v1 in its margin, while the automatic first-page date reads 2024-11-26; this does not establish a new submission version.
- **Passages read:** Introduction, pp.1–4; equation (3.4) in §3; the no-local-collapsing theorem in §4.1; §13, “Sketch of the proof of geometrization.”
- **Result scope:** entropy and monotonicity methods, local control, and singularity analysis for Ricci flow. This paper gives only a sketch of the geometrization route and assigns surgery details elsewhere; alone it must not be labeled a complete proof of geometrization.
- **Problem positioning:** reviews Hamilton's program step by step and identifies the missing injectivity-radius control beyond curvature control.
- **Theorem interface:** §4 defines local collapsing before stating the exclusion theorem for closed manifolds at finite times; the conclusion and its scope are explicitly locatable.
- **Proof architecture:** central monotone quantities → no collapsing → local control → ancient solutions and high-curvature regions. General-dimensional tools are separated from three-dimensional applications.
- **Reader navigation:** the introduction explains which formula resolves which obstacle, distinguishing explanation, rigorous proof, and sketch.
- **Transferable action:** a roadmap must state which obstacle in the next step is removed by the current section's output; label sketches, conjectures, and proved results separately.
- **Do not imitate mechanically:** omissions and sequel promises in a historical preprint do not establish the acceptability of a complete submission. Essential bridges needed by the main theorem must actually be supplied.

## P08 — Serre, *Coherent Algebraic Sheaves* (translated title; 1955)

- **Bibliography and version:** Jean-Pierre Serre, *Faisceaux algébriques cohérents*, Annals of Mathematics 61(2), 197–278; DOI [10.2307/1969915](https://doi.org/10.2307/1969915). Read in the [scan of the published paper preserved by the Collège de France](https://www.college-de-france.fr/sites/default/files/media/document/2023-11/Jean-Pierre%20Serre_Faisceaux%20alg%C3%A9briques%20coh%C3%A9rents.pdf).
- **Passages read:** introduction and contents, pp.197–199; Chapter III, §65, “Applications,” p.258, Propositions 5–8.
- **Result scope:** applies coherent sheaves and their cohomology to abstract algebraic geometry; gives module descriptions, finite-dimensionality, and vanishing of higher cohomology after sufficiently positive twists in affine and projective settings.
- **Four observations:** positioning moves from existing complex-analytic methods to abstract algebraic geometry and explains the obstacle posed by nonseparated spaces; the interface explains in advance that “variety” permits reducibility and that the sheaf–graded-module correspondence disregards differences in low degrees; the structure proceeds from general sheaf theory to affine and then projective settings; the introduction points to numbered results, and §65 gathers constructions into application propositions.
- **Transferable action:** for results translated between languages or frameworks, provide an object dictionary, the point where the old method fails, and the exact scope of the correspondence before giving usable corollaries.
- **Do not imitate mechanically:** rebuilding sheaf theory over entire chapters reflects the historical context of a foundational paper. An ordinary research manuscript should not repeat textbook material familiar to its modern audience at the same length.

## P09 — Deligne, *The Weil Conjecture: I* (translated title; 1974)

- **Bibliography and version:** Pierre Deligne, *La conjecture de Weil : I*, Publications Mathématiques de l’IHÉS 43, 273–307; DOI [10.1007/BF02684373](https://doi.org/10.1007/BF02684373). Read in the [full published text on Numdam](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf).
- **Passages read:** introduction and contents on p.273; §1, pp.274–277, Theorem (1.6), Lemma (1.7), and the reduction of the former to the latter; completion of the proof in §7, pp.298–300; first applications in §8.
- **Result scope:** for smooth projective varieties over a finite field, the complex eigenvalues of Frobenius on degree-i cohomology have absolute value q^(i/2), with corresponding independence and integrality conclusions.
- **Four observations:** positioning states directly which problem is solved; the interface identifies the precise statement and then reduces the main theorem to the lemma carrying the difficulty; the structure separates Grothendieck and Lefschetz background from original portions; section titles, internal numbering, and final applications close the proof route visibly.
- **Transferable action:** first give the complete deduction of the main result from the central technical proposition, marking which ingredients are cited and which are new.
- **Do not imitate mechanically:** background explanations reflect the six lectures behind the text. The target audience determines how much background to retain; citation count and background length are not criteria for a leading journal.

## P10 — Grothendieck, *On Some Points of Homological Algebra* (translated title; 1957)

- **Bibliography and version:** Alexandre Grothendieck, *Sur quelques points d’algèbre homologique*, Tôhoku Mathematical Journal (2) 9. Published in a first installment, pp.119–183, and a continuation, pp.185–221. This analysis concerns the first installment, DOI [10.2748/tmj/1178244839](https://doi.org/10.2748/tmj/1178244839), [original J-STAGE PDF](https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_pdf/-char/en). The continuation's DOI is 10.2748/tmj/1178244774; no detailed observations here are based on reading its body.
- **Passages read:** introduction, pp.119–121; contents, pp.121–122; §1.10, Theorem 1.10.1 on p.135; §2.4, Theorem 2.4.1 and the following Remarks on p.148.
- **Result scope:** establishes a common abelian-category framework for sheaf cohomology and derived functors of modules, including criteria for enough injectives and tools such as the spectral sequence for a composite functor.
- **Four observations:** positioning begins with a formal analogy between two theories; the interface turns existence requirements for the tools into explicit theorems; the structure moves from language to homological mechanisms, sheaves, and applications; the introduction separately lists contents, applications, and omissions, while remarks after a theorem give alternative formulations useful for checking hypotheses.
- **Transferable action:** a framework paper should first identify what is unified, which existence results it depends on, and which applications it delivers, then record the structures not yet treated.
- **Do not imitate mechanically:** the listed omissions include structures not developed; they do not justify concealing a proof gap essential to the main theorem. Nor should a manuscript invent extensive categorical language without a need.

## P11 — Wiles, *Modular Elliptic Curves and Fermat’s Last Theorem* (1995)

- **Bibliography and version:** Andrew Wiles, Annals of Mathematics 141(3), 443–551; DOI [10.2307/2118559](https://doi.org/10.2307/2118559). [Journal record](https://annals.math.princeton.edu/1995/141-3/p01); read in the [full scan of the published paper preserved at Rutgers](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf). The scan's first line is misread by OCR as volume 142; the journal record establishes volume 141.
- **Passages read:** introduction, pp.443–448, including Theorems 0.2–0.5 and the reduction for semistable curves; contents on p.454; descriptions of the sections' tasks at the opening of Chapter 1 on p.455.
- **Result scope:** proves modularity of semistable elliptic curves over the rationals and combines it with the existing Frey–Serre–Ribet route to obtain Fermat's Last Theorem. A central ring-theoretic argument depends on the companion Taylor–Wiles paper [TW].
- **Four observations:** positioning first explains modularity and its known significance; the interface distinguishes a technical lifting theorem, modularity of curves, and the Fermat corollary; the structure is organized around Galois deformations, Hecke rings, and Selmer-group estimates; chapter openings identify later uses of propositions and separate connections the reader may skip.
- **Transferable action:** map the actual dependency chain from technical theorem to principal result in the field to a famous application, giving separate attribution to steps supplied by companion papers.
- **Do not imitate mechanically:** the introduction contains substantial discovery history. That is not a requirement for every paper, and neither this paper's reputation nor its publication automatically verifies every external dependency.

## P12 — Bhargava, *Higher Composition Laws I* (2004)

- **Bibliography and version:** Manjul Bhargava, *Higher composition laws I: A new view on Gauss composition, and quadratic generalizations*, Annals of Mathematics 159(1), 217–250; DOI [10.4007/annals.2004.159.217](https://doi.org/10.4007/annals.2004.159.217). Read in the [full journal text](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p03.pdf).
- **Passages read:** §1, pp.217–219; Theorems 1 and 2 in §§2.2–2.3, pp.221–223; the ideal-class interpretation and Theorems 11 and 12 in §3.3, pp.234–236.
- **Result scope:** reinterprets Gauss composition through a composition law on integral 2×2×2 cubes and derives several composition laws related to quadratic orders and their ideal classes.
- **Four observations:** positioning poses a natural extension of familiar Gauss composition; the interface displays the new mechanism through explicit integral objects and distinguishes integral orbits from earlier work over fields; the structure gives elementary statements before unified proofs through ideal classes; navigation labels §2 an extended introduction and identifies where the theorems will be proved.
- **Transferable action:** choose a computable prototype for an abstract framework, first show how it recovers a classical result, then provide the general explanation and proof.
- **Do not imitate mechanically:** the series-wide prospect of fourteen composition laws does not mean that the first paper proves each one. Delimit the current installment's actual deliverables when organizing a series of one's own papers.

## P13 — Scholze, *Perfectoid Spaces* (2011 preprint; published 2012)

- **Bibliography and version:** Peter Scholze; publication details: Publications Mathématiques de l’IHÉS 116 (2012), 245–313; DOI [10.1007/s10240-012-0042-x](https://doi.org/10.1007/s10240-012-0042-x). Read in the [51-page PDF on the author's website](https://people.mpim-bonn.mpg.de/scholze/PerfectoidSpaces.pdf), dated 2011-11-19 on its first page. It matches the 51-page version listed at [arXiv:1111.4914v1](https://arxiv.org/abs/1111.4914v1); no word-for-word check against the 2012 published version is claimed.
- **Passages read:** contents and introduction, PDF pp.1–7; Theorems 1.7–1.11; Theorem 1.14 and the following hypersurface example and Lemma 1.15; explanation of background sources at the opening of §2.
- **Result scope:** establishes the tilting correspondence for perfectoid objects and an almost-purity framework, and proves the weight-monodromy conjecture in certain complete-intersection cases.
- **Four observations:** positioning starts from a shared difficulty in mixed characteristic; the interface proceeds from a familiar Galois-group example to equivalences for algebras and spaces; the structure interleaves central-object definitions with results; a concrete hypersurface explains the approximation lemma and why the application is restricted to complete intersections.
- **Transferable action:** identify intuition as intuition before giving a precise interface, and use an example to show where a hypothesis actually enters the proof.
- **Do not imitate mechanically:** applications to certain cases must not be presented as resolving the general conjecture. Page and theorem references here belong to the 2011 preprint and must not be transferred directly to the published version.

## P14 — Viazovska, *The Sphere Packing Problem in Dimension 8* (2017)

- **Bibliography and version:** Maryna S. Viazovska, Annals of Mathematics 185(3), 991–1015; DOI [10.4007/annals.2017.185.3.7](https://doi.org/10.4007/annals.2017.185.3.7). Read in the [full journal text](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n3-p07-p.pdf).
- **Passages read:** §1, pp.991–993; Theorem 2 (Cohn–Elkies), Theorem 3, and the reduction in §2, pp.993–995; final verification of the function conditions in §5, from p.1009 onward.
- **Result scope:** no packing of unit balls in eight-dimensional Euclidean space has density greater than the E8 lattice packing. The further uniqueness conclusion for optimal periodic packings explicitly uses an existing argument.
- **Four observations:** positioning opens with a precise density problem; the interface separates an existing upper-bound criterion from the present task of constructing a function; the structure reduces the main result to finitely many sign, normalization, and zero conditions; navigation explains the required function properties before introducing modular forms and completing their verification.
- **Transferable action:** when the innovation is a constructed certificate, list its complete requirements, prove that they imply the main theorem, and then verify the construction against each requirement.
- **Do not imitate mechanically:** the elegant short abstract serves a single, precisely stated main result. A framework paper need not be compressed to the same length, and the eight-dimensional conclusion must not be expanded to arbitrary dimensions.

## P15 — Cohen, *The Independence of the Continuum Hypothesis* (1963)

- **Version and source:** Paul J. Cohen, *PNAS* 50(6), 1143–1148 (1963), DOI [10.1073/pnas.50.6.1143](https://doi.org/10.1073/pnas.50.6.1143). [Page scans of the original on PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC221287/); scanned pp.1143–1148 were inspected. The title of this paper has no “I”; its sequel is the 1964 “II.” They must not be conflated into one complete proof.
- **Result and genre:** the first of two notes, outlining the use of forcing to construct a model in which the continuum hypothesis fails. The final paragraph defers verification of the axioms and the main conclusion to the sequel.
- **Positioning:** the opening paragraph explains Gödel's earlier consistency direction, making the remaining logical direction visible.
- **Theorem interface:** Theorem 1 lists four types of model properties and explicitly identifies the third as the subject of this installment.
- **Proof structure:** an intuitive passage first describes what the generic object must preserve, followed by a formal language, the definition of forcing, and supporting lemmas. Lemma 5 explains how the formal relation returns to truth in the model.
- **Navigation:** the role of the central Definition 6 is signposted in advance; the final page explicitly identifies the next paper's responsibilities.
- **Transferable action:** before introducing a new definition, state which step it enables; identify exactly which parts of a dependency across papers are completed in the present manuscript.
- **Do not imitate mechanically:** a historical announcement may defer proof completion. A modern complete research article cannot present the same brevity and deferred verification as a self-contained proof.

## P16 — De Giorgi, *On the Differentiability and Analyticity of Extremals of Regular Multiple Integrals* (translated title; 1957)

- **Version and source:** Ennio De Giorgi, *Sulla differenziabilità e l’analiticità delle estremali degli integrali multipli regolari*, *Mem. Accad. Sci. Torino*, ser.3, 3 (1957), 25–43. [Institutional catalog confirming the original work](https://archimede.dimai.unifi.it/archimede/matematicaitaliana/schede_opere/frontespizi/97degiorgi57.html). **The structural reading here uses the formally published Russian translation:** translated by S. N. Kruzhkov, *Matematika* 4(6) (1960), 23–38, [full translation on MathNet](https://www.mathnet.ru/php/getFT.phtml?jrnid=mat&option_lang=eng&paperid=161&what=fullt). Sections 0–4 of the translation were examined, especially pp.23–24 and 33–38. These are not page references to the Italian original.
- **Result:** under the paper's uniform-ellipticity and integrability assumptions, establishes local Hölder regularity for weak solutions and applies it to regularity of first derivatives and analyticity of extremals in the corresponding variational problems.
- **Positioning:** places existing regularity improvement from an initial smoothness assumption alongside low-regularity solutions obtained by the direct method, identifying the missing bridge.
- **Theorem interface:** Theorem I gives abstract regularity for a function class; II places elliptic-equation solutions in that class; III applies the tools to the target variational problem.
- **Proof structure:** measure and oscillation estimates → regularity → return to the original problem through difference quotients.
- **Navigation:** the introduction explains the three theorems' separate responsibilities; applications return to the function class already defined.
- **Transferable action:** distinguish the interfaces “core estimate → reusable tool → target conclusion,” making clear where the new contribution lies.
- **Do not imitate mechanically:** the translation supports structural observations, not analysis of the Italian wording. Historical notation and densely presented estimates should not be copied mechanically either.

## P17 — Fefferman, *The Multiplier Problem for the Ball* (1971)

- **Version and source:** Charles Fefferman, *Annals of Mathematics* 94(2), 330–336 (1971), DOI [10.2307/1970864](https://doi.org/10.2307/1970864). [Institutional scan of the published paper](https://web.ma.utexas.edu/users/tc/M393C-F10/SolutionsF10/Fefferman-BallMultiplierKakeya.pdf); §§1–2, printed pp.330–336, were examined.
- **Result:** in dimension greater than one, the Fourier multiplier defined by the indicator function of a ball is bounded only on L².
- **Positioning:** defines the operator, explains the original conjecture through positive results for cubes and the previously known necessary range, then states the negative conclusion.
- **Theorem interface:** immediately after Theorem 1, dimension reduction and duality turn the overall goal into the single task of treating p>2 in two dimensions.
- **Proof structure:** assume boundedness and derive a vector inequality; explain how geometric Lemma 2 yields a contradiction before proving the construction lemma.
- **Navigation:** Figures 1–4 carry specific argumentative tasks concerning construction, splitting, and disjointness. Citations identify the variant being used.
- **Transferable action:** before a difficult technical lemma, explain how the main theorem finishes if the lemma is granted, so the reader approaches the construction with its purpose in mind.
- **Do not imitate mechanically:** brief appeals to geometric obviousness and the compressed treatment of Lemma 3 do not replace detail required by the intended audience. The author's expressive comments are not conditions for a leading journal either.

## P18 — Green–Tao, *The Primes Contain Arbitrarily Long Arithmetic Progressions* (2008)

- **Version and source:** Ben Green and Terence Tao, *Annals of Mathematics* 167(2), 481–547 (2008), DOI [10.4007/annals.2008.167.481](https://doi.org/10.4007/annals.2008.167.481). [Full journal text](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p03.pdf). The reading focused on §§1–4, pp.481–492, the interfaces in §§8–10, and the organization of the appendices. This is the published version; page references from the 2004 preprint were not substituted.
- **Result:** the primes contain arbitrarily long arithmetic progressions; the paper also proves the corresponding result for subsets of the primes with positive relative upper density.
- **Positioning:** distinguishes existence, quantitative lower bounds, and stronger Hardy–Littlewood predictions rather than presenting the achieved goal as the entire conjectural picture.
- **Theorem interface:** begins with the familiar statement about primes, then passes to Theorem 3.5 for a relative pseudorandom measure.
- **Proof structure:** §2 lays out the transference principle; §§4–8 handle the abstract part; §9 onward verifies conditions for a majorant measure for the primes, separating the general mechanism from arithmetic input.
- **Navigation:** identifies Szemerédi's theorem as an external input; explains the convenience and cost of working in a finite cyclic group; distinguishes closely related terminology where needed.
- **Transferable action:** structure the abstract as “conclusion + existing input + actual new mechanism + application-specific input,” and use the same decomposition to organize the body.
- **Do not imitate mechanically:** do not force extensive machinery into a short paper. Any claim of self-containedness must identify the actual dependencies alongside it.

## P19 — Maynard, *Small Gaps between Primes* (2015)

- **Version and source:** James Maynard, *Annals of Mathematics* 181(1), 383–413 (2015), DOI [10.4007/annals.2015.181.1.7](https://doi.org/10.4007/annals.2015.181.1.7). [Full published text](https://annals.math.princeton.edu/wp-content/uploads/annals-v181-n1-p07-p.pdf). Sections 1–4, pp.383–391, and the module headings and interfaces in §§5–8 were examined.
- **Result:** any fixed number of primes occur infinitely often in intervals of bounded length. The paper gives an unconditional bound of 600 for gaps between consecutive primes and separately states bounds under stronger hypotheses.
- **Positioning:** organizes earlier advances by the levels of distribution required by previous methods, focusing on their obstacle and the new freedom rather than a chronological list of famous names.
- **Theorem interface:** Theorems 1.1–1.4 distinguish the general result, specific numbers, and conditionality. Section 2 first explains the new mechanism through the change in weights.
- **Proof structure:** §4 reduces the task to Propositions 4.1–4.3 and derives the main theorems first. Later sections separately treat sieve identities, smooth weights, and choices of large and small parameters.
- **Navigation:** explicitly attributes independent concurrent work and records fixed parameters on which constants may depend, together with local exceptions in notation.
- **Transferable action:** use a group of intermediate propositions as a proof interface, stating each one's input, output, and the later section responsible for it.
- **Do not imitate mechanically:** 600 is a historical result of this version. It must not be described as today's best bound without checking for updates. Numerical improvements and methodological innovations should also be assessed separately.

## P20 — Duminil-Copin–Smirnov, *The Connective Constant of the Honeycomb Lattice Equals √(2+√2)* (2012)

- **Version and source:** Hugo Duminil-Copin and Stanislav Smirnov, *Annals of Mathematics* 175(3), 1653–1665 (2012), DOI [10.4007/annals.2012.175.3.14](https://doi.org/10.4007/annals.2012.175.3.14). [Full journal text](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n3-p14-p.pdf), associated with arXiv [1007.0575](https://arxiv.org/abs/1007.0575). The author-site version was read first, followed by §§1–4 of the published paper, especially printed pp.1653–1661, Theorem 1, Definition 1, and Lemmas 1–2. References below use the published section numbers.
- **Result:** rigorously determines the connective constant for self-avoiding walks on the honeycomb lattice as √(2+√2).
- **Positioning:** distinguishes physical predictions from mathematical proof; the abstract places the proved local relation alongside the still-conjectural scaling limit.
- **Theorem interface:** converts the connective constant into convergence and divergence of the partition function on opposite sides of the critical parameter, then introduces the required observable.
- **Proof structure:** local identity → global identity on a finite strip → inequalities in both directions. The bridge decomposition's role is explained before its proof.
- **Navigation:** Figures 1–4 explain the objects, cancellation by pairing, strip boundaries, and bridge decomposition, respectively. Section 4 separates conjectural conformal invariance from proved theorems.
- **Transferable action:** for an exact-value result, identify separate proof responsibilities for the upper and lower bounds. Explain a new object's interface to the target immediately upon introducing it.
- **Do not imitate mechanically:** a local relation or a critical-value calculation does not establish complete discrete holomorphicity, SLE convergence, or results for other lattices.
