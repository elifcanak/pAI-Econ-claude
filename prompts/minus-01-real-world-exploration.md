# Optional Stage -1: Explore a research idea before formal modeling

## Overview

| Step | What the AI does | The researcher decides |
|---|---|---|
| 1. Pitch | Saves the unstructured pitch unchanged and returns a refined version with a search plan | Is this what I mean, and is this where to look? |
| 2. Search | Finds up to 40 clearly relevant documents and reads a little of each | |
| 3. Document list | Summarizes each document and says why it may be worth reading | Which documents to read in full, and where to store the files |
| 4. Collect, store and read | Says which chosen documents it can open and which the researcher must download, stores all files in the researcher's cloud folder, then reads each from beginning to end | Provides the missing documents |
| 5. Report | Summarizes each document, then combines the summaries into a one-minute and a five-minute overall analysis | Which research direction to pursue |

Do not start a step before the decision above it is recorded. After any change
to these steps, show the complete updated version in the conversation.

## Step 1: Refine the pitch

Save the researcher's unstructured pitch verbatim in the private project and
never change it. Ask whether this pre-model investigation is useful; skipping
does not disable later literature or reality checks.

Save `outputs/refined_pitch.md` and show it in the conversation:

1. The refined pitch: the main question, the sub-questions and the scope, in
   plain words.
2. What was changed, added or left out compared with the original. Mark every
   addition as a suggestion. Do not add assumptions or expected results.
3. Points that are unclear, as short questions, only if the answer changes the
   search.
4. The search plan, chosen for this topic. Mark anything not yet checked:
   - **Non-academic sources:** starting websites and practitioners' search words,
     covering official rules and guidance, policy reports and industry sources.
   - **Economic search words:** the terms economists use for each mechanism in
     the pitch, with one line on what each is meant to find.
   - **Journals:** those to check one by one, grouped by field, with their ABS
     rating and why they fit the topic (see `prompts/academic-search.md`).
   - **Working paper sites:** those to check, and why.

   Choose countries by where the most relevant activity is found, and add any
   the researcher names. By default use only websites and documents originally in English (official
   English versions of multilingual law count), and state what this may miss.

Record `exploration.status = awaiting_pitch_approval` and sync. Do not search
until the researcher agrees to the refined pitch and the search plan; then
record `pitch_approved = true`.

## Step 2: Search and read lightly

Use the refined pitch as the guide. Do not enter confidential terms in public
searches. Include documents that disagree with each other or with the pitch.

Search for both kinds of sources: academic papers, following
`prompts/academic-search.md`, and non-academic sources such as rules, official
guidance, policy reports, company documents and news. Record all searches in
`outputs/search_log.md`.

For each candidate read only enough to know what it contains: the abstract or
executive summary and, if useful, the introduction and conclusion. Read the
document's own text; a search-result snippet or another site's description is
not enough. Confirm title, authors, year and publisher.

List at most 40 documents. Include one only if it is clearly relevant to the
refined pitch. Stop at a lower number rather than fill the list.

## Step 3: Document list

Save `outputs/document_list.md` and show it in the conversation. Group the
documents by the question they help answer. For each one give:

- **Reference:** authors, title, year, publisher or journal, link, and length if
  known. For a journal article add its ABS rating.
- **Type:** for example theory paper, data study, law, official guidance, policy
  report, company document or news.
- **Read so far:** the exact parts read.
- **Summary:** one paragraph the length of a standard abstract (about 150 to 200
  words), in the AI's own words: the context, the question, the method or kind
  of evidence, the main content and the stated conclusions. Only what the parts
  read support.
- **Why it may be worth reading:** one or two sentences linking it to the
  refined pitch. Keep this separate from the summary.

Treat the list as an interim result, not as evidence: draw no findings from it.
Say how many academic and non-academic documents it contains, and which questions
have few or no documents.

Record `exploration.status = awaiting_document_selection` and sync. Ask which
documents to read in full; then record the choice in `selected_documents` and
set `document_selection_approved = true`.

In the same message ask where to store the files: the cloud location and the name
of the topic folder. Suggest both. See "Resource files" in
`docs/customized-workflow.md`.

## Step 4: Collect, store and read

First check access to the chosen documents only. Add to `outputs/document_list.md`
and show in the conversation two lists: those the AI can open in full, with the
version it will read, and those the researcher needs to download, with a link for
each. Follow the full-text rules in `prompts/academic-search.md`. Start reading
the accessible ones while waiting for the rest.

When the researcher says the downloads are ready, collect all files and upload
them, following "Resource files" in `docs/customized-workflow.md`. Do this without
being asked again. Repeat it whenever files are added later. A failed upload does
not stop the reading.

Read every chosen document from the first page to the last, including footnotes,
tables, figures and appendices. Read the text directly. Do not rely on a
summary, a keyword search, or a helper that reports back selected parts.

If the full text cannot be opened, or a part is unreadable, say so and ask the
researcher for a copy. Never count a partly read document as read in full. Never
commit copies of documents to either repository.

After each document, and before starting the next, add to
`outputs/reading_notes.md`:

- the pages read;
- who wrote and published it, when, and what kind of document it is;
- its question, method, evidence, conclusions and key message;
- everything it says that is relevant to any question in the refined pitch, even
  if it is a side point in the document, with the page or section, and who says
  it when the document reports someone else's statement;
- the assumptions and limits the document itself states;
- any practice it describes, step by step as far as the document goes: what
  triggers it, who acts and when, who sends what to whom, what each party knows
  and can do, who pays, benefits and bears losses, and whether taking part is
  voluntary, paid or required.

Record only what the document says. Keep the AI's own thoughts for the overall
analysis in a separate section of the notes.

If the chosen documents point to another important source, propose it; do not
add it without approval. Report progress as the number of documents fully read.

## Step 5: Report and next decision

Save a single report `outputs/real_world_exploration.md`. The structure is
always the same and needs no approval:

1. **One minute:** the overall analysis in about 200 words.
2. **Five minutes:** the overall analysis in about 1,000 words.
3. **Document summaries:** one per document read in full, then, in a separate
   section, shorter ones for documents read in part that add something important.

Write the document summaries first, then the five-minute version from them, then
the one-minute version.

### Document summaries

Give each document its own title and, below it, one line with authors,
publisher, year, number of pages and link. Then write, like an executive summary
of the document:

1. **What it is:** the type of document (for example policy report, theory paper,
   empirical analysis, law or proposal, company document, news article), its
   purpose, and how it reaches its conclusions.
2. **Key takeaways:** what its authors want the reader to take away: the main
   message, the most important findings, numbers and claims, and the challenges
   and limits they point out.
3. **Also relevant to the research questions:** anything else in the document that
   helps answer a question in the refined pitch, even when it is a side point.
   Leave this part out if there is nothing to add.

A summary contains only what that document says. Everything under its title is
understood to come from it, so do not label statements as facts or views. Do not
add interpretation, evaluation, comparison with other documents or outside
knowledge (except a plain definition of a term). Keep the document's own
strength of claim: do not turn its estimate, opinion, assumption or plan into
something firmer. When it reports what someone else says, name that person or
group. Give page or section numbers.

### Overall analysis (one minute and five minutes)

This is where the AI interprets and consolidates. Combine the document summaries
through the lens of the refined pitch. Organize by its questions, never document
by document.

Think like the researcher who wrote the pitch: someone who wants to understand
how a practice works among those involved, what economic mechanisms motivate or
hinder it, how policymakers try to influence it, and what it means for the
participants, their customers and others affected. As far as the documents allow,
the five-minute version covers:

- which distinct forms the practice takes, how many were found, how they differ,
  and which are most common;
- on what terms people take part: voluntary or required, paid or unpaid, and what
  else they gain or risk, such as access or reputation;
- which economic mechanisms drive or hinder it, and under which conditions;
- what policymakers do to promote or require it, and what is expected to change;
- what it means for the participants, their customers and others affected;
- patterns that hold broadly, and where documents or countries differ and why.

Adapt these points to the pitch; its questions come first. The one-minute version
gives only the big picture: the main answers, patterns, differences and outlook.

Name the documents each main point rests on. Word it so that the reader can tell
what the documents say from what the AI concludes. Say how strong the support is
when it matters, for example when it comes from a company describing its own
product. Every statement must be traceable to the document summaries.

### Rules for the whole report

- Rely mainly on documents read in full. A document read in part may be used when
  it contributes meaningfully; its summary states which pages were read and
  covers only those. Never use a document known only from its abstract.
- Do not use separate sections or labels for facts, views, interpretations or
  unknowns.
- Leave out what is unknown or was not found. Do not list gaps, and do not fill
  them with a guess. If a question in the pitch has no answer in the documents,
  tell the researcher in the conversation, once, and offer to look for more.
- Write for a first-time reader. Explain each term where it first appears in
  each part and in each summary, mention nothing before it is introduced, and do
  not rely on the pitch, the document list or any other file.

### Next decision

Propose two to four possible research directions in the conversation, not in the
report, each with the reason and the documents behind it. Never state a possible
model result as proven.

Ask the researcher which direction to pursue or whether more investigation is
necessary. Record `exploration.status = awaiting_direction_approval` and sync.
After explicit direction approval save `outputs/exploration_direction.md`, with
the economic questions, assumptions and competing explanations to examine, and
set status to `complete`; then choose the mode and proceed to Stage 0. If skipped,
record `skipped`. Stage 0 reads the unchanged pitch and the chosen direction
separately. Stage 2a revisits the report and reading notes, and Stage 4 records
assumptions; no stage inherits unverified claims as facts. Journal preparation
is outside this stage.
