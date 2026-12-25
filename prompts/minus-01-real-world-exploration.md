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
3. Search workflow: the exact steps, starting websites, search words and source
   allowance per step. Include searches on how common each practice is, how it
   varies, and what is expected to change. Mark websites and terms not yet
   checked. Cover academic and institutional research as
   relevant; primary operating rules, official guidance and technical
   documents; industry reports, news and participant accounts; policy reports
   from regulators, central banks or international organizations where relevant.
   Choose countries by where the most relevant activity is found, not from a
   preset list, and add any the researcher names. By default use only websites
   and documents originally in English (official English versions of
   multilingual law count), and state how this limits coverage.
4. Method for verifying source details, distinguishing claims from evidence
   and rules from practice, pilot from routine use, and outdated from current.
5. Scope, stopping rule, expected deliverable, and what is out of scope.
6. Expected connections between observations, mechanisms, and model questions,
   not predetermined assumptions or results.

Explain in plain words every term the researcher did not use, and mark which
examples came from the pitch and which are unverified suggestions.

Show the full search workflow in the conversation, not only in the file. After
every adjustment show the complete updated version before asking for approval.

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

## Structure approval

After collecting the evidence and before writing the report, save
`outputs/report_structure.md` with the actual headings in order, what was found
under each, a sample section using the labels below, and the source list. Show
the structure in the conversation. Record
`exploration.status = awaiting_structure_approval` and sync. Do not write the
report until the researcher approves; then record `structure_approved = true`.

## Deliverable and next decision

Save a single report `outputs/real_world_exploration.md` following the approved
structure. It has three reading levels, in this order, each readable alone:

1. One minute: the big picture across all findings (see below).
2. Five minutes: key terms, main answers, the distinctions that matter and the
   research directions.
3. 20 minutes: the detailed findings. Source details and method follow, for
   checking only.

The one-minute summary combines the detailed findings; it is not a list of
examples and adds nothing the detailed findings do not support. Write it last,
in about 200 words. As far as the evidence allows, it says:

- how things generally work today and which practices are most common;
- which patterns hold broadly, where practice diverges, how much, and why;
- what is changing and what is expected next, including regulation;
- what this means, and the biggest unknown.

Name a specific case only if the big picture is unclear without it. Say how
"most common" was judged. Attribute each expectation about the future to its
source, or label it as interpretation; never state it as fact. If the evidence
cannot support a general statement, say so.

In the detailed findings, under each topic keep four labels separate, in this order:

- **Fact:** confirmed in a named source.
- **View:** what a named party says or believes, who they are, and what they may
  gain from it.
- **Interpretation:** the AI's own reading of the evidence.
- **Unknown:** not found or not verifiable.

Write for a first-time reader. Explain each term where it first appears in each
reading level, mention nothing before it is introduced, and do not rely on the
plan, the pitch or any other document. Keep modeling ideas under research
directions only.

The detailed findings include:

- A comparison of arrangements and traceable answers to every pitch question.
- Concrete example paths, sources, date, exact evidence, and unknowns.
- Links from observations to possible actions, information, timing, costs,
  benefits, constraints, assumptions, competing mechanisms and candidate
  economic questions (including welfare/policy where relevant). Explain how
  each material alternative could change the proposed economic analysis.
- A shortlist of promising research directions, rationale, limits, and open
  factual questions; no would-be equilibrium conclusion stated as proven.

Do not carry out incremental searches once further work is unlikely to change
the decision.

Ask the researcher which direction to pursue or whether more investigation is
necessary. Record `exploration.status = awaiting_direction_approval` and sync.
After explicit direction approval save `outputs/exploration_direction.md` and
set status to `complete`; then choose the mode and proceed to Stage 0. If skipped,
record `skipped`. Stage 0 reads the unchanged pitch and the chosen direction
separately. Stage 2a revisits the report and Stage 4 records assumptions; no stage
inherits unverified claims as facts. Journal preparation is outside this stage.
