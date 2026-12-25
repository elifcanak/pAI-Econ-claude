# Optional Stage -1: Explore a research idea before formal modeling

## Inputs and approval

Read the researcher's unchanged unstructured pitch, including examples, hunches,
questions, uncertainties and any proposed mechanisms. Preserve it in the
private project. Ask whether this pre-model investigation is useful; skipping
does not disable later literature or reality checks. No external investigation
before the researcher approves the plan.

Propose and save `outputs/exploration_plan.md` including:

1. Main objective and questions, mapping to each part of the pitch.
2. Initial categories/arrangements and how to identify material alternatives.
3. Sources and search approach: academic and institutional research as
   relevant; primary operating rules, official guidance and technical
   documents; industry reports, news and participant accounts; policy reports
   from regulators, central banks or international organizations where relevant.
4. Method for verifying source details, distinguishing claims from evidence
   and rules from practice, pilot from routine use, and outdated from current.
5. Scope, stopping rule, expected deliverable, and what is out of scope.
6. Expected connections between observations, mechanisms, and model questions,
   not predetermined assumptions or results.

Record `exploration.status = awaiting_plan_approval` in state.json; update the
handover and synchronize authorized files. Explicitly ask for approval. Amend
the plan if requested; do not research until approval is recorded.

## Approved investigation

Find distinct arrangements, including alternatives not mentioned in the pitch.
For each arrangement reconstruct one concrete, documented example in order:
what triggers it; who acts and when; who sends what, to whom; what each party
knows; what the recipient can do; who pays, benefits and bears losses; whether
participation is voluntary, compensated, mandatory or governed by regulation.
If a step cannot be verified, label it unknown; if an example is hypothetical,
label it explicitly and do not present it as observed practice. Use dated,
linked evidence with exact sections/pages where available. Do not enter
confidential terms in public searches. Verify material details against primary
sources where possible and record disagreements, missing evidence and limits.
Distinguish documented findings from inferences and modeling suggestions.

## Deliverable and next decision

Save a single report `outputs/real_world_exploration.md` with:

- Five-minute executive summary and the main distinctions that matter.
- A comparison of arrangements and traceable answers to every pitch question.
- Concrete example paths, sources, date, exact evidence, and unknowns.
- Links from observations to possible actions, information, timing, costs,
  benefits, constraints, assumptions, competing mechanisms and candidate
  economic questions (including welfare/policy where relevant). Explain how
  each material alternative could change the proposed economic analysis.
- A shortlist of promising research directions, rationale, limits, and open
  factual questions; no would-be equilibrium conclusion stated as proven.
- Detailed evidence and method for a longer reading; do not carry out
  incremental searches once further work is unlikely to change the decision.

Ask the researcher which direction to pursue or whether more investigation is
necessary. Record `exploration.status = awaiting_direction_approval` and sync.
After explicit direction approval save `outputs/exploration_direction.md` and
set status to `complete`; then choose the mode and proceed to Stage 0. If skipped,
record `skipped`. Stage 0 reads the unchanged pitch and the chosen direction
separately. Stage 2a revisits the report and Stage 4 records assumptions; no stage
inherits unverified claims as facts. Journal preparation is outside this stage.
