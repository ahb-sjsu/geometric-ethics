# Geometric Ethics v1.31: what changed

Prepared 2026-11-29. Source: `source/Geometric-Ethics-v1.31.docx`. The edits are the script
`.build/edits_v1_31.py`, which turns the v1.30 document into this one (52 edits). Each edit names
the text it changes and stops the script if that text is missing or occurs more than once.

v1.31 applies the repairs that fall to this book from the survey of the series of 2026-11-28
(`erisml-lib/tools/series-build/volume15-2026-11-28/`: INVENTORY section 5, the reports
`geometric-ethics-core.md` and `geometric-ethics-part-vi.md`, and decisions S4 and S5 of
`DECISIONS-S1-S7.md`), under the repair rules G1 to G14 of the 2026-11-26 survey. Nothing is
moved to another volume. No result is added and none is strengthened. Locations are given by
section and by the opening words of the paragraph, since the master is a Word document; every
change shows in the built page of that chapter.

New notes in the text have the form "(v1.31, 2026-11-29: …)", after the "(v1.30: …)" notes of
the previous version.

## 1. Harm conservation (§12.7, §18.8, §17.13; INVENTORY section 5, ruling S14)

**What the record withdrew.** Ledger `GE-HARM-CONSERVATION` (class withdrawn): "Conservation of
Harm: harm is a conserved quantity of moral dynamics, in the sense of a conservation law obtained
from a symmetry via Noether's theorem", withdrawn by the author on 2026-06-19 (before v1.24) "and
replaced by the weaker claim of representation-invariance of harm accounting". The withdrawing
commit (8601fa2) says: "The defensible claim is representation-invariance of harm accounting, not
a conservation law", and that it edited text nodes only, so "the 2,126 equations are untouched".
What the record keeps: Theorem 12.1 (`GE-THM-12-1`, Conditional Theorem: if the moral Lagrangian
is invariant under re-description, the Noether charge is conserved along extremal paths),
Definition 12.2 (harm as that charge, Modeling Axiom), Axiom A4, and the invariance of harm
accounting under re-description. Core Objects states the kept result as "Noether-inspired
modeling result", "conditional on BIP + Lagrangian". CHANGES-v1.29 section 5 renamed the two
section titles that still named the thesis.

So a sentence was marked only where it asserts the conservation as a fact about moral dynamics,
without the condition of Theorem 12.1.

- **§12.7, Consequence 4, first paragraph.** Was: "If harm accounting is invariant, then
  unrepaired harm persists as *moral debt* — an outstanding balance on the harm ledger that does
  not decay with time or re-description." Now: "If the conservation law of Theorem 12.1 holds (it
  is conditional on the BIP and holds along extremal paths within a stratum), unrepaired harm
  persists as *moral debt* — …". Invariance under re-description does not give persistence in
  time; the formal statement that follows ("H(t) = H(t₀) for all t > t₀" when no restorative
  action occurs) is the conservation of Theorem 12.1 within the model and is unchanged.
- **§12.7, Consequence 4, "This is a strong claim with implications for historical injustice …".**
  Now "Within the model, this has implications for historical injustice. …", and the paragraph
  ends with the note: "(v1.31, 2026-11-29: persistence in time is not a consequence of the
  invariance of harm accounting under re-description. It is the Noether conservation of Theorem
  12.1, conditional on the BIP. Asserted of history without that condition, it is the
  conservation of harm that the book withdrew as a thesis in v1.24; what the book keeps is the
  invariance of harm accounting under re-description and, within the model, the conditional
  Theorem 12.1.)" The sentences on slavery, genocide and colonial exploitation are kept.
- **§18.8, "The conservation law is a geometric result about the moral manifold itself."** Was:
  "This is a fact about moral geometry, not about any particular computational system." Now:
  "This is a result about the moral geometry of the framework, conditional on the BIP (Theorem
  12.1), not about any particular computational system.", with a note in the same form. The two
  components the paragraph lists (gauge invariance; Noether conservation from U(1)ₕ) are the kept
  results and are unchanged.
- **§17.13, summary list.** Was: "Harm conservation across re-description is supported
  (**supported**)". Now: "Harm accounting is invariant under re-description (**supported,
  indirectly: §17.6**)". The claim is the kept one; the name was the withdrawn one, which v1.29
  removed from the titles. "Indirectly" is the status the §17.8 table gives the same row
  ("Supported (indirect)").
- **Not edited, because each states the conditional result the record keeps:** §12.6, "The
  conservation law states: dℋₐ/dt = 0 for each a, along any extremal path" (the conclusion of
  Theorem 12.1 under Definition 12.2, two paragraphs after the theorem and its domain of
  validity); and the "conserved Noether charge [Theorem (conditional on BIP)]" of the Preface and
  of Core Objects, which carry the condition in their tag.
- The ledger row gains a history entry (see Ledger).

## 2. §17.11, Discovery 1: D₄ as history (core report E4)

- Was: "This discovery was the empirical origin of the non-commutative framework in Chapter 12."
  Now: "This discovery was the empirical origin of the non-commutative framework of earlier
  versions, which encoded it in Chapter 12 as the non-abelian group D₄. v1.25 withdrew D₄ (§8.4);
  the book now attributes order dependence to curvature of the continuous connection (Chapter 10)
  or to departures from the structure, and the data do not yet separate the two (restated in
  v1.31, 2026-11-29)."
- Rule: the G9 form (a withdrawn result stated as history). Checked against CHANGES-v1.25
  section 1 ("Interpretive change": "v1.25 attributes order dependence to curvature of the
  continuous connection (Ch. 10), or to departures from the structure, and says the data do not
  yet separate the two") and against Stage 3 of "From Discovery to Formalization" in the same
  section, which was already marked ("v1.24 encoded it as the non-abelian D₄, now withdrawn").

## 3. §17.14, the code corpus: software, not evidence (core report S1; decision S4)

The section presented code size and "millions of simulated advice-column dilemmas" as
"definitive empirical validation", and gives no number or run record for those runs. Decision S4:
a simulated case presented as evidence for a claim that stays is marked where it stands. The
section is kept; what presented it as evidence is reworded to "illustrates".

- A paragraph is added after the heading: "Status of this section (added in v1.31, 2026-11-29).
  It describes the software built with the book. Code size, simulated runs and the compilation and
  testing of the software show that the framework can be implemented; they are not empirical
  evidence for its claims about moral reasoning, and this section reports no measured result. The
  measured results are those of Sections 17.2 to 17.11, with the limits of Section 17.7." (The
  form is that of Chapter 24's "Status of the evidence in this chapter (added in v1.29)".)
- "To provide this definitive empirical validation" → "To provide such a proof of concept" (the
  paragraph before speaks of "an operational proof of concept").
- erisml-lib paragraph: "This library proves that the tensor hierarchy (Chapter 6) is not merely
  a mathematical metaphor, but a computationally tractable architecture for AI safety." → "This
  library illustrates that the tensor hierarchy (Chapter 6) can be implemented as a computational
  architecture for AI safety." "The sheer scale of this implementation demonstrates that
  structural containment can be programmatically executed without collapsing into the failures of
  scalar RLHF." → "The implementation illustrates how structural containment can be executed in
  code; the measurements of relabeling made so far are reported in Section 18.9."
- sqnd-probe paragraph: "By running millions of simulated advice-column dilemmas, this engine
  actively measures the gauge structure in moral reasoning, locating the exact activation energies
  and phase transitions required to traverse Whitney stratified boundaries." → "It runs simulated
  advice-column dilemmas, which illustrate how the gauge structure and the stratum boundaries of
  the framework could be probed. A simulation is not a measurement of moral reasoning."
- agi-hpc paragraph: "demonstrate how this geometry scales to Embodied, High-Performance
  Computing environments, answering the critical engineering question of compositional
  containment at scale." → "illustrate how this geometry can be run in Embodied, High-Performance
  Computing environments. The formal composition guarantees for multi-system containment remain
  open (§29.8)." Checked against §29.8, which says those guarantees "remain open".
- "Revised Summary": "The computational corpus definitively falsifies this critique. We know that
  moral reasoning possesses a gauge structure … because we have built the 1.2-million-line probe …
  We know that tensor-based moral contraction is a viable alternative to specification gaming
  because we have written the 1.5-million-line compiler capable of executing it." → "The
  computational corpus answers part of this critique: the framework's objects can be built and
  executed. Building the 1.2-million-line probe does not show that moral reasoning possesses a
  gauge structure or adheres to the Bond Invariance Principle; only what the probe measures could,
  and its measurements are reported, with their limits, in Sections 17.2 to 17.11. Writing the
  1.5-million-line compiler shows that tensor-based moral contraction can be executed, not that it
  is a viable alternative to specification gaming."
- "Therefore, the ultimate empirical evidence for Geometric Ethics is not found solely in the text
  of this manuscript, but in the successful compilation, execution, and continuous integration of
  the systems designed to enforce it." → "The successful compilation, execution, and continuous
  integration of these systems are evidence that the framework can be implemented, not empirical
  evidence for its claims about moral reasoning."
- The line counts (2.8 million, 1.51M, 1.26M, "1.2-million-line", "1.5-million-line") are not
  changed: no record of them was checked (see Open).

## 4. §17.4 and §17.5: findings with no record (INVENTORY section 5; core report U10, U11)

- **§17.4, "Preliminary Findings".** A note is added under the heading: "(v1.31, 2026-11-29: the
  data behind the findings below are not in the released repositories, and the text does not say
  who the players were. The study of people with this instrument has been proposed and has not
  been run (§17.7b), so these findings do not come from such a study.)" The run-in label "Gate
  discreteness confirmed." becomes "Gate discreteness."; "The consistency across independent
  measurement methods (corpus analysis and interactive game) is evidence that the correlative
  symmetry rate reflects …" becomes "Consistency across independent measurement methods (corpus
  analysis and interactive game) would be evidence, once the game data are released, that …".
  The four findings themselves are kept.
  - **Checked against:** §17.7b ("A human order-effect study using the Dear Ethicist instrument has
    been proposed, with ethics review before recruitment; it has not been run"); the repositories
    the game comes from: `sqnd-probe` (the game; its tracked files hold the game, the letters, the
    BIP results and a telemetry module, and no record of play sessions or of these findings; its
    `docs/GROUND_TRUTH_DISCOVERY_PLAN.md` plans automated runs with language models as "players"),
    `non-abelian-sqnd` and this repository (`experiments/` holds the GE-007 item pool only). The
    form of the note is that of the v1.25 marking of the fuzz study ("its data are not in the
    released repositories").
- **§17.5, Prediction 1, "Status."** Was: "Preliminary evidence from the Dear Ethicist probes
  suggests similar violations in *moral* contexts, but the sample sizes are not yet sufficient for
  definitive conclusions." Now: "No test of such violations in *moral* contexts has been run.
  (v1.31, 2026-11-29: earlier versions said that preliminary evidence from the Dear Ethicist
  probes suggested similar violations; no such test is recorded.)" Checked against CHANGES-v1.25
  section 3: "Total probability: the book did not claim it, but erisml.org did. No test has been
  run."

## 5. The nine dimensions: completeness (core report E9, E10; ledger GE-PURITY-COMPLETENESS, refuted)

- **§5.3, "Sufficiency."** Was: "This subsumption is not proof of completeness, but it provides
  strong evidence that the nine dimensions capture the space of considerations that diverse
  ethical traditions have independently identified as morally relevant." Now: "This subsumption
  is not proof of completeness, and completeness has since been refuted by its own condition:
  identity attack carries signal the nine miss, and purity and loyalty, which have no cell in the
  grid, also passed a gate (see “What the measurements say” below)", with a note giving the old
  wording. Checked against §5.3 "What the measurements say (v1.25)", Coverage ("The falsification
  condition stated above is met"), and the ledger row (refuted; purity at AUROC 0.811, identity
  attack at 0.80).
- **§5.3, "Formal Statement".** The paragraph after Definition 5.2 began "We say “at least”
  because …", but Definition 5.2 does not say "at least", and did not in v1.24 or in the v1.23
  document (checked in both). Now: "Domain-specific refinements may introduce additional
  dimensions (…); Definition 5.2 counts the coordinates of the canonical chart, and such
  refinements extend the chart. And we say “at generic points” …". The last clause follows §5.3
  ("The nine are best read as a versioned interface with extension channels").
- **Appendix E, Objection 3, the response.** Was: "Response: the nine dimensions are not chosen but
  derived. The Whitney stratification theorem requires that the moral manifold have at least as
  many dimensions as the codimension of its constraint surfaces. The empirical claim (Study 4,
  Appendix C) is that factor analysis of human moral judgments recovers ≥ 8 independent factors —
  a prediction that is falsifiable and has not been engineered." Now: "Response: in part the
  objection is right. The count of nine is a design choice: the nine dimensions are a canonical
  engineering chart, derived from the 3 × 3 scope/mode grid for coverage and auditability, not a
  discovered empirical dimensionality (§5.3). What can be tested is coverage and independence, and
  the measurements have qualified both: on learned representations of text, identity attack
  carries signal the nine miss, purity and loyalty, which have no cell in the grid, also passed a
  gate, four axes do no better than a single general-valence channel, and the validated axes have
  effective rank 5.19 of 8 (§5.3). Study 4 (Appendix C), a factor analysis of human moral
  judgments, has not been run.", with a note giving the old answer. Checked against §5.3 ("The
  status of the number nine": "a canonical engineering chart, derived from the 3x3 scope/mode grid
  … not a discovered empirical dimensionality"; "the specific count of nine is a design choice";
  and the Coverage, Independence and Count paragraphs) and Appendix C ("offered as a research
  program, not as completed studies").
- **Appendix E, E.3 criterion (iii)** ("If factor analysis … recovers fewer than 6 independent
  factors …"). A note is added: "(v1.31, 2026-11-29: on learned representations of text the
  validated axes have effective rank 5.19 of 8, below six (§5.3), so read literally this criterion
  is met there; whether the shortfall is a property of the training data or of moral space is not
  yet known, and Study 4, on human judgments, has not been run.)" Checked against §5.3 ("The
  measured value is below six …, so read literally that test has failed"; "the data cannot yet
  tell the two apart").

## 6. Appendix D.5, the climate case: the warming figure (core report S2; decision S4)

The inputs of Step 6 were labelled hypothetical; its conclusions were not.

- Step 6: "This residue is not abstract: it translates to approximately 0.3°C of additional
  warming, disproportionately harming climate-vulnerable nations like N₃." → "In this constructed
  case the residue is put at approximately 0.3°C of additional warming, which would fall
  disproportionately on climate-vulnerable nations like N₃. The figure is illustrative: the case
  contains no climate model."
- Step 6, "Where the loss concentrates": "The contraction loss of the NDC framework is
  systematically biased toward powerful nations, a structural inequity that the Shapley analysis
  makes visible." → "In this constructed case the contraction loss is biased toward powerful
  nations, because the hypothetical commitments were chosen to reflect political feasibility. The
  case illustrates how a Shapley analysis would make such a bias visible; it is not evidence about
  the actual NDC framework."
- D.6: "contraction loss has measurable physical consequences (0.3°C additional warming)" →
  "contraction loss is given an illustrative physical reading (0.3°C of additional warming in the
  constructed case)".
- **Checked against:** the case's text (five constructed nations N₁ to N₅; "Hypothetical NDC
  commitments (reflecting political feasibility)"; no conversion from emissions to temperature)
  and its reference script, erisml-lib `src/erisml/examples/appendix_d_cs5_climate.py`, which
  computes no warming. The value 0.3°C is kept, as the case's own illustrative figure.

## 7. Theorem 21.3 becomes Theorem 21.3 and Conjecture 21.1 (decision S5)

Added on the coordinator's instruction, after *Geometric Medicine* split its Theorem 13.1, the
same statement, on the same day.

- **The proof, read in full.** "(1) follows from the definition: Delta MI(t) >= 0, so MI(T) is
  non-decreasing." Complete: Definition 21.6 makes each increment a sum of terms max(0, β − τ)·1[·]
  ≥ 0, and MI(T) is their running sum. "(2) is an empirical claim formalized as follows: …
  forced crossing of boundary k … permanently alters the estimate": the permanence is asserted,
  and MI_crit, the threshold in the statement, is defined nowhere in the book. "(3) follows from
  the definitions: burnout affects g(n) capacity, moral injury affects h(n) calibration; these are
  independent components of f(n) = g(n) + h(n)": burnout has no definition in the model (§21.5
  describes it in words), and f being a sum of g and h does not make the two quantities
  independent. Parts 2 and 3 are not proved.
- **Now.** "Theorem 21.3 (Moral Injury Accumulation). Moral injury is cumulative: MI(T) is
  monotonically non-decreasing. No event subtracts from cumulative moral injury. (v1.31,
  2026-11-29: earlier versions stated two further properties as parts 2 and 3 of this theorem;
  they are now Conjecture 21.1.)", followed by "**Proof**. The statement follows from the
  definition: Delta MI(t) >= 0, so MI(T) is non-decreasing. []". Then "Conjecture 21.1
  (Irreversibility Above Threshold and Independence from Burnout). [Conjecture; earlier text stated
  it as a theorem, as parts 2 and 3 of Theorem 21.3. Definition 21.6 defines MI(T) as a sum of
  increments and does not model how h(n) changes as the sum grows: MI_crit is not defined, and the
  permanent alteration of h(n) is asserted, not derived (the sketch below calls it an empirical
  claim). Burnout has no definition in the model, so its independence from moral injury is
  asserted, not derived.] Moral injury has two further structural properties:", the former items
  2 and 3 unchanged (now numbered 1 and 2), and "**Sketch**." with the former arguments (2) and
  (3), renumbered (1) and (2), with the closing [] removed. The status line uses S5's form with
  "as parts 2 and 3 of Theorem 21.3" added, as *Geometric Medicine* did; the conjecture's title is
  Medicine's (Conjecture 13.1). Conjecture 21.1 is the first conjecture number in Chapter 21 (the
  script checks that none existed).
- **References updated in this book.** §21.12, item 4: "A mathematical theory of moral injury:
  cumulative, irreversible, and formally distinct from burnout." → "A mathematical theory of moral
  injury: cumulative (Theorem 21.3), and conjectured to be irreversible above a threshold and
  distinct from burnout (Conjecture 21.1)." Chapter 1, "The Arc of the Book", Part VI paragraph:
  "that moral injury is cumulative manifold damage distinct from burnout," → "that moral injury is
  cumulative manifold damage (conjectured to be distinct from burnout),". Left unchanged:
  Prediction 2 of §21.10 (it proposes the test of the dissociation); §21.11 item 4 (about part 1);
  §28.13 ("Chapter 21 … established the theory of moral injury as cumulative heuristic damage",
  which names the cumulative property and §21.5's framing, not the conjecture).
- **References in the other volumes** (searched in every clone under
  `C:\Users\abptl\.claude\jobs\ef41ba4b\tmp\work\`): none cites Ethics Theorem 21.3 by number.
  `geometric-medicine/CORRECTIONS-2026-11-29.md` (line 109) records that Ethics has the same
  statement; this section is the repair it asked for. In this repository `formal/README.md` lists
  `GE-THM-21-3` with "1 PASS" from `check_ch20_21_econ_clinical.m`, a check of part (1), which is
  what remains a theorem.

## 8. Theorem 28.1: "requires" (Part VI report, section 4.6 item 8)

- **The proof, read in full.** "The six jus ad bellum criteria are necessary conditions for the
  war-path to dominate: … If any condition fails, there exists a peace-path that dominates on the
  full manifold." That is the necessary direction: a justified war satisfies the six conditions.
  Nothing argues that the six together make the war-path dominate.
- **Was:** "The decision to go to war is justified if and only if the war-path geodesic on the full
  military decision complex satisfies entry conditions on specified dimensions:". **Now:** "A
  justified decision to go to war requires that the war-path geodesic on the full military
  decision complex satisfy entry conditions on specified dimensions:", and the statement ends with
  "(v1.31, 2026-11-29: earlier versions said “is justified if and only if”. The proof below argues
  that each condition is necessary: if any fails, a peace-path dominates on the full manifold. That
  the six together make the war-path dominate is not shown.)" This is the repair v1.30 made to
  Theorem 21.4.
- **Restatements.** The script checks that "justified if and only if" occurs nowhere else. The
  summary in §28.14 ("the decision to go to war is justified only when six dimensional conditions
  are simultaneously satisfied") states the necessary direction and is unchanged. No other volume
  cites Theorem 28.1.

## 9. Chapter 25: Stern's 0.1% (Part VI report, O-25b; an outside fact)

- **§25.1.** Was: "Nicholas Stern (2006) used a social discount rate of r = 0.1%,". Now: "Nicholas
  Stern (2006) used a pure time discount rate of 0.1% a year (the rate at which the welfare of later
  generations is discounted; his discount rate on consumption is higher, because it also discounts
  for the growth of consumption),".
- **§25.4.** Was: "A low discount rate (Stern: 0.1%) implies that future damages are nearly as
  significant as present ones. The policy difference between these two rates is …". Now: "A low
  pure time discount rate (Stern: 0.1%) gives the welfare of future generations nearly the weight
  of present welfare; it does not by itself make the discount rate on consumption low, which also
  depends on the growth of consumption (Stern Review, technical annex to Chapter 2). The policy
  difference between these two choices is …".
- **Checked against the Stern Review** (*The Economics of Climate Change*, 2006), Part I, the
  technical annex to Chapter 2 ("2A Ethical Frameworks and Intertemporal Equity"), read from the
  Review's text: δ is "the pure time discount rate" (p. 45-46); the discount rate is ρ = η·ċ/c + δ
  (equation 8, p. 46); "For δ=0.1 per cent there is an almost 10% chance of extinction by the end
  of a century … that is the case we shall focus on later in the review" (p. 47); "using a low δ
  does not imply a low discount rate" (p. 48). No figure for Stern's consumption discount rate is
  added: the annex gives none, and the 1.4% quoted elsewhere was not checked against the Review.
- Not changed: Nordhaus "r = 3-5%", "costing 1-2% of global GDP", and the chapter's claims that
  "the difference is entirely in the choice of a single scalar parameter" and that "Both Stern and
  Nordhaus are wrong" (the discount-rate model is ruling S10's O-25a, open).

## 10. §13.5: a stray equation (core report E11)

The paragraph "Empirical observation (February 2026)" ended with an equation object that belongs
to no sentence: "6.3σ p < 10⁻²¹ Π̂ₐΠ̂_b ≠ Π̂_bΠ̂ₐ" (three fragments run together). It is already in the
v1.24 source. It showed, unqualified, the p < 10⁻²¹ that CHANGES-v1.25 found wrong ("the test is
one-tailed binomial, and p = 1.3 × 10⁻¹⁰ at the 10% rate"). The object is removed; the paragraph's
text is unchanged. The built pages now have one math span fewer (1,261) and no new one.

## 11. Appendix F, the dependency column (INVENTORY section 5; core report section 5, E3, U6, U9)

v1.29 renumbered the section column; the dependency column kept an earlier chapter numbering
(before Chapter 11 was added). Each new entry is what the statement uses, read from the statement
in the text:

| Row | Was | Now | Read from the statement |
|---|---|---|---|
| Lemma 9.1 | Def A.1, Axiom A1–A3 | Def A.1, Axioms A1–A2 | "[Conditional on Def. A.1, condition 5; restated for V₄ in v1.25.]"; V₄ is proved from A1–A2 (Thm 12.2); A3 is withdrawn (E3) |
| Def 13.6 | Defs 12.5, 8.11 | Defs 13.5, 8.11 | the stratified Lagrangian on each side of the boundary, and the boundary cost (there is no Def 12.5) |
| Prop 13.1 | Defs 12.1–12.2 | Defs 13.1–13.2 | a state and two observables: moral Hilbert space, moral observable (U6) |
| Prop 14.2 | Defs 13.1–13.2 | Defs 14.3, 14.5 | P on M_inst and ∂P/∂Σ_ab: institutional manifold, structure tensor (U9) |
| Prop 15.1 | Defs 14.1–14.2 | Defs 15.1–15.2 | a contraction and its moral residue |
| Prop 15.2 | Defs 14.1, 11.2 | Defs 15.1, 12.2 | a contraction and the harm charge |
| Prop 15.4 | Defs 14.1–14.2 | Defs 15.1–15.2 | a maximin contraction and its residue |

Prop 19.2 ("Defs 18.1, 14.1") is not changed: neither those numbers nor their one-chapter shift
(Defs 19.1, 15.1) name what the statement uses (an ErisML specification and a compilation
backend). See Open.

## Preface

"A note on version 1.31" is added.

## Ledger

62 claim files change. Every change appends a dated history entry (2026-11-29) saying what changed
and why. No class changes and no ID is renamed.

- **56 rows: the section in `scope` and in the first evidence `source`.** These are the rows of the
  core report's section 5 table except GE-THM-15-1 and GE-HYSTERESIS (below). Each scope read
  "Geometric Ethics v1.24, §§X", copied from Appendix F's old section column; it now reads
  "Geometric Ethics v1.24 to v1.31, §Y", and the source "Geometric-Ethics-v1.24.tex §Y". Every Y
  was checked twice before writing: against the chapter label and heading above the statement in
  the v1.24 TeX, and against the numbered heading above it in the v1.30 docx. All 56 agree with
  the report.
- **GE-PROP-20-1 to 20-3** (Propositions 29.1 to 29.3; decision S5, last bullet). Besides the
  section, the author status is updated to the text's label: the scope now gives "author status:
  Proposition (with proof, no status tag), Appendix F: Conjecture/Proposal", and an evidence entry
  records the v1.31 label. The first evidence entry keeps the status carried over from Appendix F.
  IDs not renamed; the scope says the ID keeps the registry's earlier number.
- **GE-THM-15-1.** Scope corrected ("Book ch.15, tagged [Proved] …, Absent from Appendix F's
  registry" described the book before v1.29, as its 2026-11-26 entry noted): it now gives §15.6, the
  conditional tag since v1.29 and the Appendix F row. An evidence entry records the current label.
- **GE-HYSTERESIS.** Scope "§16.10/§17.10" → "§17.10" (§16.10 is "The Modesty of the Framework").
- **GE-AXIOM-A3.** Status "classified" → "withdrawn", recording the withdrawal of CHANGES-v1.25
  section 1; scope "author status: Modeling Axiom in v1.24, Withdrawn since v1.25"; an evidence entry
  records the text's "[Withdrawn in v1.25.]" and Appendix F's "Withdrawn". The class stays
  exploratory, as for the six rows withdrawn with D₄ in this ledger (GE-THM-12-3, GE-LEMMA-9-1,
  GE-PROP-8-3 and others record their withdrawal in `status`). Its two `uses` dependents
  (GE-LEMMA-9-1, GE-PROP-8-3) were already withdrawn, so no live row is suspended.
- **History entries for the text changes:** GE-THM-21-3 (the split of section 7), GE-THM-28-1
  ("requires"), GE-HARM-CONSERVATION (what v1.31 marked, what it left as the kept conditional result,
  and that the 2026-08-25 check counted the phrase, not the content).

**Conformance.** `PYTHONUTF8=1 python …/philosophy-engineering/tools/pe_lint.py --ledger . --level L2`,
before and after: "CONFORMING at L2" both times, with identical output (245 claims; P2 PASS; P1
PASS, retro_fraction 0.922). At L3 the output is also identical before and after: the four P4
support-cap errors of `ledger/CONFORMANCE-BASELINE.json` and four warnings; against that baseline,
"CONFORMING at L3 AGAINST BASELINE: 0 new error(s), 4 acknowledged". The edits add no finding.

## Formal checks

No statement marked Proved is changed, so `formal/lean` and `formal/matlab` are not rerun. Theorem
21.3 (untagged) keeps part (1), the part the MATLAB check covers; Theorem 28.1 (untagged) loses a
direction its proof never argued.

## Checks

- `python .build/edits_v1_31.py source/Geometric-Ethics-v1.30.docx source/Geometric-Ethics-v1.31.docx`:
  52 edits. The v1.30 document is removed from `source/` (one docx is kept; git keeps the history).
- `python .build/build_ethics.py` (VERSION = "1.31"), then `--check`: "up to date: 49 sections, 13
  images (v1.31)", exit 0. The coverage check reports the same six paragraphs as before, all
  omitted by design (the author block of the title page and the heading "Table of Contents").
- `.build/series_check.py` does not run on this volume, before or after: it imports a `build.py`
  that `.build/` does not have (it picks up the PyPA `build` package and stops with
  "AttributeError: module 'build' has no attribute 'detect_repo_name'"), and the series kit's copy
  (`erisml-lib/tools/series-build/series_check.py --repo-root .`) reports "no source files found",
  since the master is a Word document and there are no Markdown chapters. In its place, every math
  span of the 50 built pages was parsed with `.build/katex_check.js` (KaTeX 0.16.11) before and
  after: 5 failures both times, the same five (three `\mspace` spans in Chapters 4 and 5 and two
  `\right.\ ` endings in Chapters 13 and 15, all from v1.30); 1,262 spans before, 1,261 after (the
  removed equation of section 10), none added.

## Open, for the author

Unchanged from CHANGES-v1.30: the three findings that need new mathematics (Proposition 8.5(i),
Proposition 8.1, MORAL-PATHFIND); §10.5's N = 640 evaluations; the source of Chapter 24's
per-religion results; "the trust hysteresis identified in Chapter 9" in Chapter 25; the F1
attribution in the §17.7a table; the statements Appendix F does not list; "confirmed" in five
general sentences of the front matter and Part I; Appendix B's "Chapter 18.6" and the index entry
"holonomy … non-abelian"; "with known accuracy" in the Part VI notes. New:

1. **Harm accounting, the rest of ruling S14.** §17.6 "Temporal persistence" and "Euphemism
   detection" present corpus analyses with no source or numbers, the first as evidence for the
   persistence of harm in time (the same thesis as Consequence 4). Settled by a source record for
   the two analyses, or by the S14 ruling; until then they are unchanged. The wider harm wording the
   core report lists under U4 (§12.10 to §12.11 and the coda, §15.10, §30.2, Chapters 1, 3, §10.12)
   was not edited: it waits for S14.
2. **§17.4, who the players were.** Settled by a record of the play sessions (or the statement that
   they were language models, as the design plan in sqnd-probe proposes). If the players were
   models, the findings should say so as Chapter 17 does for the order effects.
3. **Appendix F, Prop 19.2.** "Defs 18.1, 14.1" names a grounding predicate and a collective tensor
   the statement does not use, and the one-chapter shift (Defs 19.1, 15.1) does not fit it either.
   Settled by the author naming the definitions the compilation residue rests on.
4. **Props 29.1 to 29.3: Appendix F's status.** Appendix F says Conjecture/Proposal; the text gives
   each a proof. The ledger now records both. Settled by the author's ruling on Appendix F (core
   report U17; the MATLAB checks record one FAIL for Prop 29.3 on v1.24, corrected in v1.25).
5. **Ledger rows not yet made:** Conjecture 21.1; angular contestedness (falsified, §17.7b; core
   report E8); the null interference test (§17.5 Prediction 3); the statements listed in v1.29 open
   item 10. GE-THM-22-1 still gives author_status "untagged" for a tagged conjecture (Part VI report
   §4.3). Rows corrected in v1.25 (GE-LEMMA-20-1, GE-THM-23-1, GE-THM-26-5, GE-THM-27-5) still lack a
   history entry for the correction.
6. **§17.14's line counts** (2.8 million in total; 1.51M and 1.26M in the headings; "1.2-million-line
   probe", "1.5-million-line compiler", where the 1.51M is erisml-lib, not the compiler). Settled by a
   line count of the repositories at a stated commit.
7. **Two more stray equation objects** carry a qualified, not withdrawn, number: "6.3σ" at the end
   of the closing paragraph of §17.13 and "× 6.3σ" at the end of a paragraph of §30.5 (core report section 6,
   item 5). Settled by reading each against the sentence it ends; they were not part of this pass.
8. **Chapter 25, the rest of the discount-rate passage.** Nordhaus's "r = 3-5%" (2007) and Stern's
   "1-2% of global GDP" were not checked against their sources; whether Stern and Nordhaus are "both
   wrong" (Ethics) or "correct on different dimensions" (*Geometric Economics* Ch. 15) is ruling S10
   (O-25a).
9. **`series_check.py` for this volume.** It needs a docx-aware entry (or the move of the book to
   Markdown chapters, INVENTORY section 9 step 3) before it can check Ethics.

## Build

`python .build/edits_v1_31.py source/Geometric-Ethics-v1.30.docx source/Geometric-Ethics-v1.31.docx`,
then `python .build/build_ethics.py` (VERSION = "1.31") and `--check`. Not committed and not
published.
