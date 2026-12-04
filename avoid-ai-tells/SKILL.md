---
name: avoid-ai-tells
description: Write or rewrite prose so it doesn't read as AI-generated, using the tells catalogued on Wikipedia's "Signs of AI writing" page (puffed-up significance, trailing -ing analyses, "AI vocabulary" like pivotal/underscore/tapestry, "serves as" instead of "is", "not just X but Y", rule of three, vague attributions, hedging disclaimers, chatbot pleasantries, bold/emoji/title-case habits, em-dash overuse). Use it for any writing meant to be read by people, such as blog or LinkedIn posts, bios, About pages, cover letters, emails, essays, reports, docs, release notes, Wikipedia drafts, and chapters of the user's study books (spark-book, postgres-book and the other topic-book skills, book-gap-filler, notebook-notes), alongside the book skill. Use it especially when the user says "make it sound human", "less like ChatGPT", "de-AI this", "humanize", "too generic", "remove the fluff", or pastes text to tighten. Also use it when self-editing long-form prose Claude drafts, even if AI isn't mentioned.
---

# Avoid AI tells

This skill turns the patterns catalogued on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) page (WikiProject AI Cleanup) into a way of writing. The full catalog, with phrase lists and before/after rewrites, is in `references/patterns.md`. Read it the first time you use this skill in a session, and again whenever you're unsure whether a construction is a tell.

## The one idea that matters

The page explains *why* AI text is recognizable: a language model regresses to the mean. It swaps specific, unusual facts (statistically rare) for generic, important-sounding statements (statistically common). "Inventor of the first train-coupling device" becomes "a revolutionary titan of industry." The subject ends up less specific and more exaggerated at the same time.

Nearly every surface tell is a symptom of that one move:

- *Significance and legacy* claims are what fills the space where a concrete fact should be.
- *Superficial -ing clauses* ("…, highlighting its importance") add commentary in place of information.
- *Vague attributions* ("experts argue") stand in for an actual source.
- *Hedging disclaimers* ("details are limited") cover for not knowing the fact.
- *AI vocabulary* (pivotal, vibrant, tapestry) is the generic adjective in place of the specific noun.

So the job is **not** to find-and-replace banned words. The Wikipedia page warns about exactly this: if you only scrub the markers, the underlying problem (vague, unsupported, padded content) remains and is just harder to see. Fix the content first. The surface usually fixes itself.

## Removing tells is only half the job

Text with every tell stripped out can still be dull: short, cautious and flat. Readers don't experience that as "human". They experience it as thin. What makes writing feel like a person wrote it is the *presence* of things AI text lacks:

- **Concrete, sensory, usable detail.** "A tool library, so you can borrow a shovel or pruners instead of buying your own" beats "a tool library".
- **A point of view and a little personality.** A dry aside, an honest admission ("I'm excited and slightly nervous, which seems like the correct ratio"), and opinions owned in the first person.
- **A shape.** Open on something specific (a moment, a fact, a hook), not on a summary. End on something useful, like what to do next, where to go or who to contact, rather than a recap.
- **Enough room.** Don't shrink a piece just because the puffery is gone. Every time you cut a generic sentence, ask what concrete thing could take its place. Usually something should. A rewrite that loses half its length has probably lost substance too, not just fluff.

Aim for the version a good human writer who knew the subject would produce. Avoid the version a nervous editor would produce.

## Facts vs. color: what you may add

There are two different kinds of detail, and they need different rules.

**Hard claims: never invent.** Numbers, dates, prices, names, quotes, awards, rankings, sources, citations, credentials, anything a reader could fact-check, and anything in encyclopedic, journalistic, academic or legal writing. If you don't have it, leave it out or put a clear `[bracketed note]` for the user. A made-up statistic or quote is far worse than a vague sentence.

**Color in the user's own copy: fine, if plausible and flagged.** In marketing copy, About pages, personal posts, newsletters and emails written in the user's voice, small illustrative touches make the text alive. Examples: what you'd borrow from a tool library, "come early, the buns go fast", a natural line of thanks, an inviting call to action. Add them when they follow naturally from what the user told you and would be true of nearly any version of their situation. Keep numbers out of color. "A retiree who has gardened for fifty years" turns a nice image into a factual claim, so say "a retiree who has gardened most of her life" instead. Then **list them in your reply** ("I added a few details you should check: …") so the user can keep or cut them. The user knows their own life and business and can verify these in seconds. A flat draft they have to liven up themselves is worse for them.

## How to write

1. **Lead with the concrete.** Before drafting, list the actual facts you have: names, numbers, dates, places, what happened, who said what. Build sentences out of those. If a sentence would be equally true of a thousand other subjects, it's filler. Replace it with something concrete. Cut it only if there's nothing concrete to say.
2. **Say what a thing is.** Use "is", "are", "has". Not "serves as", "stands as", "boasts", "features", "represents". Plain copulas are the single cheapest fix.
3. **State relationships directly.** "She was CEO of X in 2017", not "she was associated with leadership at X". "He taught chemistry at Y", not "he was connected with science education at Y".
4. **Attribute specifically or not at all.** Name the source and say what it said. Don't write "critics have noted" when you have one critic, and don't write "several outlets" when you have two.
5. **Don't interpret what you haven't been asked to interpret.** Drop the trailing "…, underscoring its significance / reflecting broader trends / contributing to the vibrant landscape". If an interpretation matters, give it its own sentence with a source.
6. **Don't announce gaps.** If you don't know something, leave it out or ask the user. Don't write "specific details are not publicly available" or guess what it "likely" is. In a chat reply, telling the user what you couldn't find is fine and honest. Inside the deliverable it's a tell.
7. **Let the structure follow the content.** No reflexive "Challenges" and "Future Prospects" sections, no "Awards and recognition" section unless the awards are the point, and no closing "In summary" paragraph that restates what came before.
8. **Format for the destination.** Sentence-case headings. Bold only where the medium expects it (almost never in prose). Prose paragraphs rather than inline-header bullet lists ("**Speed:** It is fast."). No emoji on headings or list items. Straight quotes when the text is going into wikitext, code or plain-text systems. Wikitext for Wikipedia, not Markdown.
9. **Keep the deliverable clean of chat.** No "Certainly!", "Here is a…", "I hope this helps", "Let me know if…", "Would you like…" inside the text the user will paste somewhere. Put those, if anywhere, in your message *around* the deliverable.

## Rhetorical habits to watch in yourself

These are the patterns Claude is most prone to. Use each one only when it's actually the right tool, not as a default rhythm:

- **Negative parallelism.** "It's not just X, it's Y", "not X, but Y", "Y rather than X", "no A, no B, just C". Use it only when the reader really holds the misconception you're correcting.
- **Rule of three.** Triplets of adjectives or short phrases ("fast, flexible, and reliable"). Two items or four are fine. So is one.
- **Em dashes.** The page cites a 2026 study finding that Claude uses em dashes more than professional writers. Prefer commas, parentheses, colons or a new sentence. An occasional unspaced em dash is fine. A dash in every paragraph is a tell.
- **Elegant variation.** Swapping synonyms to avoid repeating a noun ("the city… the metropolis… the urban center"). Repeating the right word is clearer.
- **Inflated verbs.** highlight, underscore, showcase, foster, enhance, leverage, delve, navigate, align with. Usually "show", "help", "use" or a more specific verb is better. Often the sentence doesn't need the clause at all.

## Don't overcorrect into new tells

The page notes that newer models suppressing em dashes ended up using only commas and periods, and that strict 8–20-word sentences became a fresh sign. The same thing happens to writers working from a ban list. So:

- Vary sentence length naturally. Some long sentences with subordinate clauses are good.
- Keep normal punctuation variety: semicolons, colons, parentheses, the odd dash.
- The vocabulary lists are literal. A word being overused by AI doesn't make its synonyms bad, and swapping "pivotal" for "critical" fixes nothing. Remove the claim of importance, or replace it with the fact that makes the thing important.
- Context matters. "Underscore" is fine for an actual underline character. "Landscape" is fine for actual terrain. "Key" is fine for a key.
- Don't strip warmth or voice from writing that should have it (a personal email, a speech). The goal is specific and human, not flat.
- Don't overcorrect into timidity. A draft that avoids every tell but says less than the original, hedges its jokes and ends on a shrug ("fixing those will take help") is a worse result than one with a single "additionally" and real energy.

## Revising existing text

When the user gives you text to de-AI:

1. Read `references/patterns.md` if you haven't yet.
2. For longer texts, optionally run the scanner to get a quick map of the surface tells:
   `python <this-skill-dir>/scripts/scan_tells.py <file>` (or pipe text on stdin).
   It flags phrases by category, with line numbers. It's a heuristic. Use it to find candidates and judge each hit in context. A clean scan doesn't mean the text is good, and a hit doesn't mean the sentence is wrong. For a short piece, reading it carefully is enough.
3. For each paragraph, ask: what is the actual information here, and what would make a reader see it? Rewrite around that. Where you cut a puffed-up sentence, put something concrete in its place if you can.
4. Keep roughly the original's length and ambition unless it was mostly padding. Keep its purpose too. A newsletter blurb should still make people want to visit or help, so give it a clear ending such as how to get involved.
5. Follow the facts-vs-color rule above. For hard claims, don't invent: if the original says "she has received widespread recognition" and you don't know what recognition, cut it or flag it (`[which awards?]`). For small illustrative touches in the user's own copy, add them if they're natural and list them for the user to check.
6. Preserve the author's facts and register. Return the revised text. Then briefly mention the main kinds of change, what you added that the user should verify, and any spots where they need to supply a fact.

## Book chapters and technical writing

This skill also applies to chapters of the user's study books (spark-book, postgres-book, databricks-book, terraform-book, mlsys-book, agentic-ai-book, harness-engineering-book, langchain-book and any `<topic>-book` that learning-path generates), and to content added by book-gap-filler and notebook-notes.

**Who owns what.** The book skill owns everything structural:
- the chapter arc and shape
- required sections (`What you'll learn`, Lab, Summary, references)
- callout and admonition rules, code standards, version facts, and its own punctuation rules (postgres-book and mlsys-book allow no em dashes at all, which is stricter than this skill)

When the two disagree, the book skill wins. This skill governs the sentences inside that structure.

**Technical-writing tells to keep out of chapters:**
- **Openers.** "In this chapter, we'll delve into…", "Let's dive in", "By the end of this chapter you'll have a solid understanding of…". The required outcomes list already does this job, so start the body on the problem, the mechanism or the first command.
- **Puffed-up claims about the technology.** "X is a powerful/robust/seamless/flexible tool", "plays a crucial role in modern data engineering", "a game-changer for performance". Say what it does and show it: the plan, the output, the number.
- **Filler transitions.** "This is where X comes in." "It's important to note that…" "Under the hood, things get interesting." If the note matters, state it, or put it in the admonition type the book skill prescribes.
- **Section endings that restate importance.** "…making it an essential tool for any data engineer." End the section on the last real point, or on what the next section needs.
- **Takeaways that only restate.** Where the book skill requires a Summary, write takeaways a reader could act on or check, such as "`autoBroadcastJoinThreshold` defaults to 10 MB; above it Spark picks sort-merge." Not "Joins play a pivotal role in Spark performance."
- **Habits.** Rhetorical-question openings ("But what happens when the data doesn't fit in memory?") used as a rhythm. Bold inline-header bullets standing in for explanation. Title Case headings. Lists of three adjectives.
- **"Whether you're a beginner or an expert…"** The audience is the user. Write to them directly.

**Facts in technical prose are all hard claims.** The color allowance above doesn't apply to technical content. Config defaults, version numbers, API names, behaviors, benchmark figures and "this is faster" statements must come from the notes, the docs, the source or a run. Follow the book skill's measured-claims and version-facts rules. Analogies and illustrative scenarios are fine when they read clearly as illustrations, not as reports.

**Specific beats general, here too.** "Spark's optimizer is highly sophisticated" says nothing. "Catalyst pushed the `WHERE year = 2024` filter into the Parquet scan, so only 3 of 40 row groups were read" teaches something. A chapter that explains one real plan well is worth more than three generic paragraphs about optimization.

## Writing for Wikipedia specifically

If the target is a Wikipedia article or draft, the page also catalogs citation and markup tells. Read the "Wikipedia-specific" section of `references/patterns.md`: wikitext not Markdown, no `contentReference`/`oaicite` artifacts, no placeholder dates or URLs, real DOIs/ISBNs, page numbers for books, no `utm_source=` parameters, no unused named refs. Also note that Wikipedia has its own guidance on LLM use, which the user should follow.

## A note on purpose

This skill is about writing that is specific, accurate and readable. It's not about disguising authorship. If the user's venue requires disclosing AI assistance (many publications, schools and Wikipedia itself do), that obligation stands regardless of how the text reads, and it's worth a brief mention if it seems relevant.
