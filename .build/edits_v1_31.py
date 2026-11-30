#!/usr/bin/env python3
"""The edits that turn source/Geometric-Ethics-v1.30.docx into v1.31.

    python .build/edits_v1_31.py source/Geometric-Ethics-v1.30.docx source/Geometric-Ethics-v1.31.docx

v1.31 applies the repairs of the series survey of 2026-11-28 that fall to this book (see
CHANGES-v1.31.md): withdrawn and unsupported statements still asserted in the text are marked
or restated, two theorems are brought to what their proofs show (decision S5), one outside fact
is corrected against its source, and Appendix F's dependency column is renumbered. No result is
added and none is strengthened. As in edits_v1_30.py, each edit finds its paragraph, run or
table cell by text that must occur exactly once, and the script stops on the first edit whose
target is missing or ambiguous.
"""

from __future__ import annotations

import copy
import sys

import docx
from docx.oxml.ns import qn

SRC, DST = sys.argv[1], sys.argv[2]
d = docx.Document(SRC)
P = d.paragraphs
TEXT = [p.text for p in P]  # the v1.30 text of each paragraph: every anchor is matched against it
done = []


def one(startswith: str):
    hits = [p for p, t in zip(P, TEXT) if t.startswith(startswith)]
    assert len(hits) == 1, (startswith[:50], len(hits))
    return hits[0]


def one_exact(text: str, style: str):
    hits = [p for p, t in zip(P, TEXT) if t == text and p.style.name == style]
    assert len(hits) == 1, (text, style, len(hits))
    return hits[0]


def only_in(text: str, startswith: str) -> None:
    """Check that, in v1.30, a phrase occurs in one paragraph (the one being edited) and in no table."""
    hits = [t for t in TEXT if text in t]
    assert len(hits) == 1 and hits[0].startswith(startswith), (text, len(hits))
    assert not [c for tb in d.tables for r in tb.rows for c in r.cells if text in c.text], text


def replace_in_run(p, old: str, new: str) -> None:
    """Replace text that lies inside a single run of paragraph p."""
    runs = [r for r in p.runs if old in r.text]
    assert len(runs) == 1 and runs[0].text.count(old) == 1, (old[:50], len(runs))
    runs[0].text = runs[0].text.replace(old, new)
    done.append(old[:60])


def new_paragraph_after(anchor, like, text: str):
    """Insert after `anchor` a paragraph with the paragraph properties of `like` and one plain run."""
    new_p = copy.deepcopy(like._p)
    for child in list(new_p):
        if not child.tag.endswith("}pPr"):
            new_p.remove(child)
    anchor._p.addnext(new_p)
    para = docx.text.paragraph.Paragraph(new_p, anchor._parent)
    para.add_run(text)
    done.append("+ " + text[:60])
    return para


def copy_paragraph_after(anchor, src):
    """Insert after `anchor` a full copy of paragraph `src` (properties and runs)."""
    new_p = copy.deepcopy(src._p)
    anchor._p.addnext(new_p)
    return docx.text.paragraph.Paragraph(new_p, anchor._parent)


def delete_paragraph(p) -> None:
    p._p.getparent().remove(p._p)
    done.append("- " + p.text[:60])


def remove_math(p, expected: str) -> None:
    """Remove the one equation object of paragraph p whose text is `expected`."""
    hits = [c for c in p._p if c.tag == qn("m:oMath")
            and "".join(t.text or "" for t in c.iter(qn("m:t"))) == expected]
    assert len(hits) == 1, (expected, len(hits))
    p._p.remove(hits[0])
    done.append("- math " + expected[:50])


def table_with_header(*header: str):
    hits = [t for t in d.tables if [c.text.strip() for c in t.rows[0].cells][: len(header)] == list(header)]
    assert len(hits) == 1, (header, len(hits))
    return hits[0]


def row_of(table, first_cell: str):
    hits = [r for r in table.rows if r.cells[0].text.strip() == first_cell]
    assert len(hits) == 1, (first_cell, len(hits))
    return hits[0]


def set_cell(cell, old: str, new: str) -> None:
    """Replace the whole text of a one-paragraph, one-run cell, checking what was there."""
    assert cell.text == old, (old, cell.text)
    assert len(cell.paragraphs) == 1 and len(cell.paragraphs[0].runs) == 1, old
    cell.paragraphs[0].runs[0].text = new
    done.append(f"table: {old[:30]} -> {new[:30]}")


WITHDRAWN_HARM = (
    "it is the conservation of harm that the book withdrew as a thesis in v1.24; what the book keeps is the "
    "invariance of harm accounting under re-description and, within the model, the conditional Theorem 12.1"
)

# ============================================================ 1. Harm conservation (§12.7, §17.13, §18.8)
# Ledger GE-HARM-CONSERVATION (withdrawn 2026-06-19, before v1.24; commit 8601fa2): the thesis that
# harm is a conserved quantity of moral dynamics is withdrawn; representation-invariance of harm
# accounting is kept, and the Noether conservation stays as a theorem conditional on the BIP
# (GE-THM-12-1, Conditional Theorem; the equations were left unchanged by the withdrawal).
# §12.6 "The conservation law states: dH_a/dt = 0 ... along any extremal path" is that conditional
# result and is not edited.
p = one("If harm accounting is invariant, then unrepaired harm persists as")
replace_in_run(
    p,
    "If harm accounting is invariant, then unrepaired harm persists as ",
    "If the conservation law of Theorem 12.1 holds (it is conditional on the BIP and holds along extremal "
    "paths within a stratum), unrepaired harm persists as ",
)
p = one("This is a strong claim with implications for historical injustice.")
replace_in_run(
    p,
    "This is a strong claim with implications for historical injustice.",
    "Within the model, this has implications for historical injustice.",
)
replace_in_run(
    p,
    " and has a definite, gauge-invariant magnitude.",
    " and has a definite, gauge-invariant magnitude. (v1.31, 2026-11-29: persistence in time is not a "
    "consequence of the invariance of harm accounting under re-description. It is the Noether conservation "
    "of Theorem 12.1, conditional on the BIP. Asserted of history without that condition, "
    + WITHDRAWN_HARM + ".)",
)
only_in("This is a fact about moral geometry", "The conservation law is a geometric result")
p = one("The conservation law is a geometric result about the moral manifold itself.")
replace_in_run(
    p,
    "This is a fact about moral geometry, not about any particular computational system.",
    "This is a result about the moral geometry of the framework, conditional on the BIP (Theorem 12.1), not "
    "about any particular computational system. (v1.31, 2026-11-29: earlier versions called it “a fact "
    "about moral geometry”. Stated without its condition, " + WITHDRAWN_HARM + ".)",
)
only_in("Harm conservation across re-description", "Harm conservation across re-description")
p = one("Harm conservation across re-description is supported (")
replace_in_run(p, "Harm conservation across re-description is supported (",
               "Harm accounting is invariant under re-description (")
replace_in_run(p, "supported", "supported, indirectly: §17.6")

# ============================================================ 2. §17.11, Discovery 1: the D₄ origin as history
p = one("This discovery was the empirical origin of the non-commutative framework in Chapter 12.")
replace_in_run(
    p,
    "This discovery was the empirical origin of the non-commutative framework in Chapter 12.",
    "This discovery was the empirical origin of the non-commutative framework of earlier versions, which "
    "encoded it in Chapter 12 as the non-abelian group D₄. v1.25 withdrew D₄ (§8.4); the book now attributes "
    "order dependence to curvature of the continuous connection (Chapter 10) or to departures from the "
    "structure, and the data do not yet separate the two (restated in v1.31, 2026-11-29).",
)

# ============================================================ 3. §17.14: software, not evidence (SIMULATED)
h = one_exact("17.14 Coda: The Philosophy Engineering Code Corpus", "Heading 2")
p = one("The empirical evidence presented thus far—derived from the Dear Abby corpus")
new_paragraph_after(
    h, p,
    "Status of this section (added in v1.31, 2026-11-29). It describes the software built with the book. "
    "Code size, simulated runs and the compilation and testing of the software show that the framework can "
    "be implemented; they are not empirical evidence for its claims about moral reasoning, and this section "
    "reports no measured result. The measured results are those of Sections 17.2 to 17.11, with the limits "
    "of Section 17.7.",
)
p = one("To provide this definitive empirical validation, the theoretical findings")
replace_in_run(p, "To provide this definitive empirical validation, the theoretical findings",
               "To provide such a proof of concept, the theoretical findings")
p = one("While Chapter 19 formalizes the ErisML specification")
replace_in_run(
    p,
    "This library proves that the tensor hierarchy (Chapter 6) is not merely a mathematical metaphor, but a "
    "computationally tractable architecture for AI safety.",
    "This library illustrates that the tensor hierarchy (Chapter 6) can be implemented as a computational "
    "architecture for AI safety.",
)
replace_in_run(
    p,
    "The sheer scale of this implementation demonstrates that structural containment can be programmatically "
    "executed without collapsing into the failures of scalar RLHF.",
    "The implementation illustrates how structural containment can be executed in code; the measurements of "
    "relabeling made so far are reported in Section 18.9.",
)
p = one("To directly measure the quantum normative dynamics described in Chapter 13")
replace_in_run(
    p,
    "By running millions of simulated advice-column dilemmas, this engine actively measures the gauge "
    "structure in moral reasoning, locating the exact activation energies and phase transitions required to "
    "traverse Whitney stratified boundaries.",
    "It runs simulated advice-column dilemmas, which illustrate how the gauge structure and the stratum "
    "boundaries of the framework could be probed. A simulation is not a measurement of moral reasoning.",
)
p = one("Furthermore, supporting repositories such as agi-hpc")
replace_in_run(
    p,
    "demonstrate how this geometry scales to Embodied, High-Performance Computing environments, answering the "
    "critical engineering question of compositional containment at scale.",
    "illustrate how this geometry can be run in Embodied, High-Performance Computing environments. The formal "
    "composition guarantees for multi-system containment remain open (§29.8).",
)
p = one("The historical critique of mathematical ethics is the accusation")
replace_in_run(
    p,
    "The computational corpus definitively falsifies this critique. We know that moral reasoning possesses a "
    "gauge structure and adheres to the Bond Invariance Principle because we have built the 1.2-million-line "
    "probe to empirically measure its symmetries. We know that tensor-based moral contraction is a viable "
    "alternative to specification gaming because we have written the 1.5-million-line compiler capable of "
    "executing it.",
    "The computational corpus answers part of this critique: the framework’s objects can be built and "
    "executed. Building the 1.2-million-line probe does not show that moral reasoning possesses a gauge "
    "structure or adheres to the Bond Invariance Principle; only what the probe measures could, and its "
    "measurements are reported, with their limits, in Sections 17.2 to 17.11. Writing the 1.5-million-line "
    "compiler shows that tensor-based moral contraction can be executed, not that it is a viable "
    "alternative to specification gaming.",
)
p = one("Therefore, the ultimate empirical evidence for Geometric Ethics")
replace_in_run(
    p,
    "Therefore, the ultimate empirical evidence for Geometric Ethics is not found solely in the text of this "
    "manuscript, but in the successful compilation, execution, and continuous integration of the systems "
    "designed to enforce it.",
    "The successful compilation, execution, and continuous integration of these systems are evidence that "
    "the framework can be implemented, not empirical evidence for its claims about moral reasoning.",
)

# ============================================================ 4. §17.4, the Dear Ethicist findings, and §17.5
# §17.7b: "A human order-effect study using the Dear Ethicist instrument has been proposed ...; it has
# not been run." No record of the play sessions is in the released repositories.
h = one_exact("Preliminary Findings", "Heading 3")
p = one("Gate discreteness confirmed.")
new_paragraph_after(
    h, p,
    "(v1.31, 2026-11-29: the data behind the findings below are not in the released repositories, and the "
    "text does not say who the players were. The study of people with this instrument has been proposed and "
    "has not been run (§17.7b), so these findings do not come from such a study.)",
)
replace_in_run(p, "Gate discreteness confirmed.", "Gate discreteness.")
p = one("Correlative symmetry is imperfect but systematic.")
replace_in_run(
    p,
    "The consistency across independent measurement methods (corpus analysis and interactive game) is "
    "evidence that the correlative symmetry rate reflects",
    "Consistency across independent measurement methods (corpus analysis and interactive game) would be "
    "evidence, once the game data are released, that the correlative symmetry rate reflects",
)
# CHANGES-v1.25: "Total probability: the book did not claim it, but erisml.org did. No test has been run."
p = one("Status. Violation of the law of total probability has been extensively documented")
replace_in_run(p, "Preliminary evidence from the Dear Ethicist probes suggests similar violations in ",
               "No test of such violations in ")
replace_in_run(
    p,
    " contexts, but the sample sizes are not yet sufficient for definitive conclusions.",
    " contexts has been run. (v1.31, 2026-11-29: earlier versions said that preliminary evidence from the "
    "Dear Ethicist probes suggested similar violations; no such test is recorded.)",
)

# ============================================================ 5. §5.3 and Appendix E: completeness (GE-PURITY-COMPLETENESS, refuted)
p = one("Sufficiency. The claim is that these nine dimensions")
replace_in_run(
    p,
    "This subsumption is not proof of completeness, but it provides strong evidence that the nine dimensions "
    "capture the space of considerations that diverse ethical traditions have independently identified as "
    "morally relevant.",
    "This subsumption is not proof of completeness, and completeness has since been refuted by its own "
    "condition: identity attack carries signal the nine miss, and purity and loyalty, which have no cell in "
    "the grid, also passed a gate (see “What the measurements say” below). (v1.31, 2026-11-29: earlier "
    "versions said the subsumption provides strong evidence that the nine dimensions capture the space of "
    "considerations that diverse ethical traditions have identified as morally relevant.)",
)
p = one("We say “at least” because domain-specific refinements")
replace_in_run(
    p,
    "We say “at least” because domain-specific refinements may introduce additional dimensions",
    "Domain-specific refinements may introduce additional dimensions",
)
replace_in_run(
    p,
    "expand the local coordinate description). And we say",
    "expand the local coordinate description); Definition 5.2 counts the coordinates of the canonical chart, "
    "and such refinements extend the chart. And we say",
)
p = one("Objection 3: Overfitting to philosophical taxonomy.")
replace_in_run(
    p,
    "Response: the nine dimensions are not chosen but derived. The Whitney stratification theorem requires "
    "that the moral manifold have at least as many dimensions as the codimension of its constraint surfaces. "
    "The empirical claim (Study 4, Appendix C) is that factor analysis of human moral judgments recovers ≥ 8 "
    "independent factors — a prediction that is falsifiable and has not been engineered.",
    "Response: in part the objection is right. The count of nine is a design choice: the nine dimensions are "
    "a canonical engineering chart, derived from the 3 × 3 scope/mode grid for coverage and auditability, "
    "not a discovered empirical dimensionality (§5.3). What can be tested is coverage and independence, and "
    "the measurements have qualified both: on learned representations of text, identity attack carries signal "
    "the nine miss, purity and loyalty, which have no cell in the grid, also passed a gate, four axes do no "
    "better than a single general-valence channel, and the validated axes have effective rank 5.19 of 8 "
    "(§5.3). Study 4 (Appendix C), a factor analysis of "
    "human moral judgments, has not been run. (v1.31, 2026-11-29: earlier versions answered that the nine "
    "dimensions are not chosen but derived, from the Whitney stratification theorem, and that Study 4 would "
    "recover at least eight independent factors.)",
)
p = one("(iii) Moral dimensions are not independent.")
replace_in_run(
    p,
    "the nine-dimensional manifold is an overparameterization and the framework’s dimensional claims are "
    "false.",
    "the nine-dimensional manifold is an overparameterization and the framework’s dimensional claims are "
    "false. (v1.31, 2026-11-29: on learned representations of text the validated axes have effective rank "
    "5.19 of 8, below six (§5.3), so read literally this criterion is met there; whether the shortfall is a "
    "property of the training data or of moral space is not yet known, and Study 4, on human judgments, has "
    "not been run.)",
)

# ============================================================ 6. Appendix D.5 (climate): the warming figure is illustrative
p = one("The moral residue is 2.264 Gt of unreduced emissions")
replace_in_run(
    p,
    "This residue is not abstract: it translates to approximately 0.3°C of additional warming, "
    "disproportionately harming climate-vulnerable nations like N₃.",
    "In this constructed case the residue is put at approximately 0.3°C of additional warming, which would "
    "fall disproportionately on climate-vulnerable nations like N₃. The figure is illustrative: the case "
    "contains no climate model.",
)
p = one("Where the loss concentrates:")
replace_in_run(
    p,
    "The contraction loss of the NDC framework is systematically biased toward powerful nations, a structural "
    "inequity that the Shapley analysis makes visible.",
    "In this constructed case the contraction loss is biased toward powerful nations, because the "
    "hypothetical commitments were chosen to reflect political feasibility. The case illustrates how a "
    "Shapley analysis would make such a bias visible; it is not evidence about the actual NDC framework.",
)
p = one("Case Study 5 (Climate) demonstrates the collective agency tensor")
replace_in_run(
    p,
    "and contraction loss has measurable physical consequences (0.3°C additional warming).",
    "and contraction loss is given an illustrative physical reading (0.3°C of additional warming in the "
    "constructed case).",
)

# ============================================================ 7. Theorem 21.3 (S5): part (1) is proved, (2)-(3) become Conjecture 21.1
# The proof: "(1) follows from the definition: Delta MI(t) >= 0"; "(2) is an empirical claim formalized
# as follows"; "(3) follows from the definitions: burnout affects g(n) capacity ...". MI_crit is never
# defined and burnout has no definition in the model. Geometric Medicine split its Theorem 13.1 the same way.
assert not [t for t in TEXT if "Conjecture 21." in t]  # Conjecture 21.1 is free
thm = one("Theorem 21.3 (Moral Injury Accumulation). Moral injury satisfies three structural properties:")
item1 = one("Cumulative: MI(T) is monotonically non-decreasing.")
item2 = one("Irreversible above threshold: Once MI(T) > MI_crit")
proof = one("Proof. (1) follows from the definition: Delta MI(t) >= 0")
replace_in_run(
    thm,
    "Moral injury satisfies three structural properties:",
    "Moral injury is cumulative: MI(T) is monotonically non-decreasing. No event subtracts from cumulative "
    "moral injury. (v1.31, 2026-11-29: earlier versions stated two further properties as parts 2 and 3 of "
    "this theorem; they are now Conjecture 21.1.)",
)
new_proof = copy_paragraph_after(thm, proof)
assert [r.text for r in new_proof.runs][0] == "Proof", [r.text for r in new_proof.runs]
new_proof.runs[1].text = ". The statement follows from the definition: Delta MI(t) >= 0, so MI(T) is non-decreasing. []"
done.append("+ Proof of Theorem 21.3, part (1) only")
new_paragraph_after(
    new_proof, thm,
    "Conjecture 21.1 (Irreversibility Above Threshold and Independence from Burnout). [Conjecture; earlier "
    "text stated it as a theorem, as parts 2 and 3 of Theorem 21.3. Definition 21.6 defines MI(T) as a sum of "
    "increments and does not model how h(n) changes as the sum grows: MI_crit is not defined, and the "
    "permanent alteration of h(n) is asserted, not derived (the sketch below calls it an empirical claim). "
    "Burnout has no definition in the model, so its independence from moral injury is asserted, not "
    "derived.] Moral injury has two further structural properties:",
)
delete_paragraph(item1)
replace_in_run(proof, "Proof", "Sketch")
replace_in_run(proof, ". (1) follows from the definition: Delta MI(t) >= 0, so MI(T) is non-decreasing. (2) is an",
               ". (1) is an")
replace_in_run(proof, " (3) follows from the definitions:", " (2) follows from the definitions:")
replace_in_run(proof, "independent components of f(n) = g(n) + h(n). []", "independent components of f(n) = g(n) + h(n).")
p = one("4. A mathematical theory of moral injury: cumulative, irreversible, and formally distinct from burnout.")
replace_in_run(
    p,
    "4. A mathematical theory of moral injury: cumulative, irreversible, and formally distinct from burnout.",
    "4. A mathematical theory of moral injury: cumulative (Theorem 21.3), and conjectured to be irreversible "
    "above a threshold and distinct from burnout (Conjecture 21.1).",
)
p = one("Part VI: Domain Applications demonstrates that the framework is not confined")
replace_in_run(p, "that moral injury is cumulative manifold damage distinct from burnout,",
               "that moral injury is cumulative manifold damage (conjectured to be distinct from burnout),")

# ============================================================ 8. Theorem 28.1: "if and only if" -> "requires"
# The proof: "The six jus ad bellum criteria are necessary conditions for the war-path to dominate ...
# If any condition fails, there exists a peace-path that dominates." Nothing argues sufficiency.
only_in("justified if and only if", "Theorem 28.1 (Jus ad Bellum as Manifold Threshold)")
p = one("Theorem 28.1 (Jus ad Bellum as Manifold Threshold).")
replace_in_run(
    p,
    ". The decision to go to war is justified if and only if the war-path geodesic on the full military "
    "decision complex satisfies entry conditions on specified dimensions:",
    ". A justified decision to go to war requires that the war-path geodesic on the full military decision "
    "complex satisfy entry conditions on specified dimensions:",
)
replace_in_run(
    p,
    "the war-path geodesic reaches the goal region with non-negligible probability.",
    "the war-path geodesic reaches the goal region with non-negligible probability. (v1.31, 2026-11-29: "
    "earlier versions said “is justified if and only if”. The proof below argues that each condition is "
    "necessary: if any fails, a peace-path dominates on the full manifold. That the six together make the "
    "war-path dominate is not shown.)",
)

# ============================================================ 9. Chapter 25: Stern's 0.1% is his pure time discount rate
# Stern Review (2006), Part I, Chapter 2, technical annex: delta is "the pure time discount rate", the
# Review focuses on delta = 0.1 per cent, the discount rate is rho = eta * (growth of c) + delta, and
# "using a low delta does not imply a low discount rate".
only_in("social discount rate of r = 0.1%", "The Stern-Nordhaus debate illustrates")
p = one("The Stern-Nordhaus debate illustrates the failure precisely.")
replace_in_run(
    p,
    "Nicholas Stern (2006) used a social discount rate of r = 0.1%,",
    "Nicholas Stern (2006) used a pure time discount rate of 0.1% a year (the rate at which the welfare of "
    "later generations is discounted; his discount rate on consumption is higher, because it also discounts "
    "for the growth of consumption),",
)
p = one("The social discount rate is the central parameter of environmental cost-benefit analysis.")
replace_in_run(
    p,
    "A low discount rate (Stern: 0.1%) implies that future damages are nearly as significant as present ones. "
    "The policy difference between these two rates is",
    "A low pure time discount rate (Stern: 0.1%) gives the welfare of future generations nearly the weight of "
    "present welfare; it does not by itself make the discount rate on consumption low, which also depends on "
    "the growth of consumption (Stern Review, technical annex to Chapter 2). The policy difference between "
    "these two choices is",
)

# ============================================================ 10. §13.5: a stray equation object
# The paragraph ends with an orphaned equation (already in the v1.24 source) holding three fragments:
# 6.3σ, the p < 10^-21 that v1.25 found wrong, and the commutator. It belongs to no sentence.
p = one("Empirical observation (February 2026). Two experiments on one language model")
remove_math(p, "6.3σp<10-21ΠaΠb≠ΠbΠa")

# ============================================================ 11. Appendix F: the dependency column
# The column kept an earlier chapter numbering (before Chapter 11 was added) where v1.29 renumbered
# the section column. Each new entry names what the statement uses, read from the statement.
T = table_with_header("Ref", "Name", "Status", "Dependencies", "§")
for ref, old, new in (
    ("Lemma 9.1", "Def A.1, Axiom A1–A3", "Def A.1, Axioms A1–A2"),  # A3 withdrawn; V4 is proved from A1-A2
    ("Def 13.6", "Defs 12.5, 8.11", "Defs 13.5, 8.11"),  # stratified Lagrangian, boundary crossing data
    ("Prop 13.1", "Defs 12.1–12.2", "Defs 13.1–13.2"),  # moral Hilbert space, moral observable
    ("Prop 14.2", "Defs 13.1–13.2", "Defs 14.3, 14.5"),  # structure tensor, institutional manifold
    ("Prop 15.1", "Defs 14.1–14.2", "Defs 15.1–15.2"),  # contraction loss, moral residue
    ("Prop 15.2", "Defs 14.1, 11.2", "Defs 15.1, 12.2"),  # contraction, harm
    ("Prop 15.4", "Defs 14.1–14.2", "Defs 15.1–15.2"),  # contraction, residue
):
    set_cell(row_of(T, ref).cells[3], old, new)

# ============================================================ Preface
p = one("This version settles seven small items.")
new_paragraph_after(
    p, p,
    "This version marks what the book’s record withdrew or cannot support, and makes smaller repairs. "
    "Sentences of Chapters 12 and 18 that asserted the persistence of harm over time, or called the "
    "invariance of harm accounting a fact, are stated as results of the model, conditional on the BIP; the "
    "conservation of harm was withdrawn as a thesis in v1.24. Section 17.14 is marked as describing "
    "software, not evidence; the Dear Ethicist findings of Section 17.4, which have no record, and the "
    "total-probability evidence of Section 17.5, which no test supports, are marked; the D₄ origin of "
    "Discovery 1 is stated as history. The completeness arguments of Section 5.3 and Appendix E are brought "
    "to the measurements of Section 5.3. Theorem 21.3 keeps the part its proof proves and the rest becomes "
    "Conjecture 21.1; Theorem 28.1 says that a justified war requires its six conditions, which is what its "
    "proof shows. Appendix D’s climate case marks its warming figure as illustrative, Chapter 25 gives "
    "Stern’s 0.1% as his pure time discount rate, a stray equation in Section 13.5 is removed, and Appendix "
    "F’s dependency column uses the current numbering. No result is added and none is strengthened.",
)
one_exact("A note on version 1.30", "Heading 3")
new_paragraph_after(p, p, "A note on version 1.31").style = d.styles["Heading 3"]

d.save(DST)
print(f"wrote {DST}: {len(done)} edits")
for x in done:
    print("  ", x)
