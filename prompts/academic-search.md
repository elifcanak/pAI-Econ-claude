# Academic search method

Used by Stage -1 (Step 2) and Stage 2. Find academic papers by searching, never
from memory. A paper remembered by the AI is only a lead: it enters a list after
it is found in one of the sources below.

## Rules

- Use neutral search words. Never send the pitch, an unpublished idea, or the
  researcher's name, email or project name to an outside service.
- Respect each site's rules. Do not search automatically where the site forbids
  it, do not complete "verify you are human" checks, and do not retry a site
  that refuses. Record it and use another source.
- Test each source at the start, because access changes. Where a free access key
  would help, the researcher creates it; never store it in either repository.

## Which journals and working papers

- By default include journal articles only from economics, finance and business
  management journals rated 4 or 4* in the current Academic Journal Guide of the
  Chartered Association of Business Schools (the "ABS" rating). Business management
  includes fields such as strategy, information systems, innovation, marketing and
  management science where they fit the topic. The researcher can change this for a
  project.
- Choose the journals that fit the topic; do not use a fixed list. Propose them
  to the researcher before searching.
- Look up each rating on https://journalranking.org/ and name the edition shown.
  This is an unofficial copy and omits some journals. If a journal is missing or
  its rating looks wrong, or the site shows an older edition than the official
  guide, mark the rating "to be confirmed" and ask the researcher to check the
  official guide, which needs a sign-in. Never give a rating from memory. Do not
  copy the list into a repository.
- Working papers have no rating. Include them from established series that fit
  the topic, such as NBER, CEPR, SSRN, central banks and international
  organizations. If a paper has since been published, apply the journal rule to
  the published version.
- When checking whether an idea is new (Stage 2), search without the rating limit.
  A paper in a lower-rated journal can still have the same idea; report it as a
  novelty risk.

## Steps

1. **Ask the researcher** for papers, authors or journals they already know, and
   use them as starting points.
2. **List the search words** in two sets: the words practitioners use, and the
   words economists use for the same mechanism. Include common synonyms.
3. **Search the catalogs** with every search phrase:
   - OpenAlex (`api.openalex.org`): main catalog; can filter by journal and year.
   - arXiv (`export.arxiv.org/api`): recent working papers.
   - Crossref (`api.crossref.org`): confirms title, authors, year, volume, pages.
   - RePEc (`ideas.repec.org`): open paper, author and series pages, including
     NBER working papers. Its search page is closed to automated tools.
   - Semantic Scholar (`api.semanticscholar.org`): second source for citations;
     slow down when it refuses.
   - An ordinary web search, for working papers on authors' and central banks'
     pages.
   - The researcher's university library search, in their own browser and with
     their sign-in, as a cross-check. Search only.
4. **Check the approved journals and working paper sites** one by one with the main
   phrases.
5. **Follow the trail:** for the five to ten most relevant papers, look at the
   papers they cite and the later papers that cite them. Repeat for any new
   highly relevant paper. Catalog links contain errors, so confirm each paper
   itself.
6. **Stop** when new searches and trails return no new clearly relevant papers.
7. **Read the abstract** of every candidate. If the main catalog has none, which is
   common for some publishers, use the paper's RePEc page, the publisher's page or
   the library search. Never summarize a paper from its title.
8. **Confirm every paper kept:** title, authors, year and venue, on the
   publisher's, the repository's or Crossref's record. Join different versions of
   the same paper and use the latest.

## Record

Save `outputs/search_log.md`: date, source, exact search words, number of
results, papers kept, and sources that could not be used. Tell the researcher in
the conversation which sources worked and what that may have missed.

## Full text

Check access only for the documents the researcher has chosen to read in full.

Use an open version first: open access, an author's page, or a working paper. If
the working paper differs from the published version, say which one was read.

A paper listed as free in a catalog may still not open; test it. For a licensed
paper, give the researcher the list of papers and library links.
The researcher checks that the library and publisher allow use with an AI tool,
then downloads the papers. Collect and store the files as described under
"Resource files" in `docs/customized-workflow.md`. Never download licensed papers
automatically or in bulk, and never commit them to a repository. If use with AI is not allowed, work from an open
version or leave the paper out.
