# Catalog of AI-writing tells

Source: [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), WikiProject AI Cleanup (CC BY-SA 4.0). Captured December 2026. Phrase lists ("words to watch") are taken from that page. The before/after rewrites are illustrative and were written for this skill.

The page frames these as *observations, not rules*. Humans produce all of them sometimes. What gives text away is the **density** and **co-occurrence** of patterns: where there's one, there are usually others.

## Contents

1. Content patterns (the root causes)
2. Language and grammar
3. Formatting and style
4. Chat leaking into the deliverable
5. Older tells (still worth avoiding)
6. Wikipedia-specific: markup and citations
7. Not tells (don't "fix" these)
8. Most common tells as of late 2026

---

## 1. Content patterns (the root causes)

### 1.1 Undue emphasis on significance, legacy and broader trends
Arbitrary details get inflated into representing or contributing to something bigger. This happens even for mundane subjects such as etymology or population figures, sometimes after a hedge that admits the subject is minor. In biology topics it shows up as tenuous ties to "the broader ecosystem" and belabored conservation status.

**Words to watch:** stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider, [distinction] matters/is important because…

- ❌ *The bakery's opening in 2019 marked a pivotal moment for the neighborhood, reflecting broader trends in artisanal food culture.*
- ✅ *The bakery opened in 2019 in a former laundromat on Alberta Street.*

**Fix:** delete the significance claim, or replace it with the concrete fact that shows significance (sales, a named review, what changed).

### 1.2 Claims that a topic shaped discussions
The subject gets placed inside "debates" or "public discussions" about other things, often as a triplet.

**Words to watch:** has/have shaped conversations/discussions/debate about; sparked discussions about X, Y and Z.

### 1.3 Undue emphasis on notability, attribution and media coverage
The text proves notability by listing *where* the subject was covered and *what kind* of outlets those are, often echoing Wikipedia's own jargon ("independent coverage"). The model's own superficial analysis is then pinned on those sources. This is most common in output from mid-2025 to mid-2026.

**Words to watch:** independent coverage; local/regional/national/[country] media outlets; music/business/tech outlets; trade publications; cited/featured/profiled in.

- ❌ *Her work has been extensively profiled across national and regional media outlets, including The Times, The Guardian and the BBC.*
- ✅ *The Guardian reviewed her 2021 debut, calling it "a slow, careful book."* (Only if that's actually what it said.)

### 1.4 Undue emphasis on identification by primary or tertiary sources (2026+)
The text over-stresses that databases, records or official listings *identify* the subject as something, in a stilted, formulaic way.

**Words to watch:** databases/records/listings/filings/materials identify/list/describe [subject] as…; was identified by [source] as…; is listed in; his/her professional profile lists.

- ❌ *Company filings identify Smith as the firm's founder.*
- ✅ *Smith founded the firm in 2011.* (Then cite the filing.)

### 1.5 Undue emphasis on online presence
**Words to watch:** maintains an active / a strong digital presence; social media presence.

### 1.6 Superficial analyses
Commentary gets tacked on as a present-participle ("-ing") clause at the end of a sentence, sometimes credited to a named source that never said it.

**Words to watch:** highlighting/underscoring/emphasizing…, ensuring…, reflecting/symbolizing…, contributing to…, cultivating/fostering…, encompassing…, enhancing…, valuable insights, align/resonate with.

- ❌ *The album was recorded in a converted barn, highlighting the band's commitment to authenticity.*
- ✅ *The album was recorded in a converted barn in Vermont over eleven days.*

### 1.7 Vague expression of connection or association
Instead of stating a relationship, the text says two things are "connected" or "associated".

**Words to watch:** in connection with/to, connected with/to, in association with, associated with (often with "particularly/widely").

- ❌ *Doe was associated with leadership of ExampleCorp in 2017.*
- ✅ *Doe was CEO of ExampleCorp in 2017.*

### 1.8 Vague attributions and overgeneralized opinions (weasel words)
Opinions are credited to an unnamed authority, one source's view is presented as widely held, "scholars" appears when one person is cited, or "such as" implies a longer list than exists.

**Words to watch:** industry reports, observers have cited, experts argue, some critics argue, several sources/publications (when few are cited), such as (before an exhaustive list).

**Fix:** name the source and what it said, or cut.

### 1.9 Outline-like "Challenges" and "Future prospects" conclusions
A formulaic closing section: "Despite its [praise], [subject] faces several challenges…", ending in vague optimism or speculation about initiatives. The tell is the rigid formula, not any mention of challenges.

**Words to watch:** Despite its… faces several challenges…; Despite these challenges; Challenges and Legacy; Future Outlook.

### 1.10 "Awards and recognition" section
"X and Y" section titles in general, and "Awards and recognition" (or "Recognition") in particular, are nearly ubiquitous in AI-generated articles.

---

## 2. Language and grammar

### 2.1 High density of "AI vocabulary"
One or two of these words is coincidence. Many of them, repeatedly, is one of the strongest tells. The words have changed over time:

| Era (approx.) | Overused words |
|---|---|
| 2023–mid-2024 (GPT-4) | additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant |
| Mid-2024–mid-2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant |
| Mid-2025–mid-2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing (plus the notability/media-coverage phrases in 1.3) |
| Mid-2026 on (GPT-6) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally (with many short 8–20-word sentences and heavy period/comma use) |
| Grok | causal, empirical, correlate, underscore |

The page's combined list also includes: *additionally* (especially at the start of a sentence), *deep dive*, *highlight* (as a verb), *landscape* (abstract), *meticulous*, *robust*, *showcase*, *tapestry* (abstract), *underscore* (as a verb).

Take the lists literally. A synonym of an overused word is not itself a tell, so don't just swap words. Context matters too: a literal underscore character or a literal landscape is fine.

### 2.2 Avoiding "is"/"are" (copula avoidance)
**Words to watch:** serves as/stands as/marks/functions as/operates as/represents [a]; boasts/features/maintains/offers [a] (meaning "has"); refers to (in a lead, as if the article were about the term); began his career as / ventured into X as (instead of "was").

- ❌ *Gallery 825 serves as the association's exhibition space. The gallery features four separate rooms.*
- ✅ *Gallery 825 is the association's exhibition space. It has four rooms.*

AI copyedits "improve" text in exactly this direction. Don't do that.

### 2.3 Negative parallelisms
The text reads as if it's correcting a misconception nobody had.

- **Not just X, but also Y:** "not only… but…", "it's not just…, it's…"
- **Not X, but Y:** "it's not…, it's…", "no…, no…, just…"
- **Y rather than X:** the reversed form, especially common in recent output.

- ❌ *This isn't just a bakery. It's a community hub.*
- ✅ *The bakery hosts a free bread-making class every second Sunday.*

### 2.4 Treating list or broad titles as proper nouns
The first sentence defines a descriptive title as if it were a real-world entity ("Historic churches of X are a collection of…").

### 2.5 Rule of three
Triplets everywhere: "adjective, adjective, adjective" or "short phrase, short phrase, and short phrase", used to make thin analysis look complete. This is especially odd in places where nobody bothers with flourishes, such as commit messages, edit summaries and short notes.

---

## 3. Formatting and style

- Title Case In Section Headings instead of sentence case.
- Bold scattered through prose, or literal `**asterisks**` where bold doesn't render.
- Inline-header vertical lists (`- **Speed:** It's fast.`) where prose would read better.
- Wrong heading levels: an H1 with the title at the top, or several H1s.
- Emoji at the start of headings or list items.
- Curly quotes (“ ” ‘ ’) pasted into systems that expect straight quotes (wikitext, code, plain text).

---

## 4. Chat leaking into the deliverable

### 4.1 Collaborative communication
Correspondence meant for the user ends up in the text itself.

**Words to watch:** a Wikipedia-style article; I hope this helps; Of course!; Certainly!; You're absolutely right!; Would you like…; is there anything else; let me know; more detailed breakdown; here is a…; check/verify/confirm… before publishing/submitting. Also watch for instructions or notes left in HTML/wiki comments (`<!-- expand this once sources exist -->`).

### 4.2 Hedging disclaimers about sources and usage
- **2023–2024 style:** didactic "it is important to note…" disclaimers, safety caveats and "this varies by jurisdiction" asides addressed to an imagined reader.
- **2024–2025 style:** claims that information "is not publicly available/documented", paired with speculation about what it "likely" is. For people: "maintains a low profile" or "keeps personal details private".
- **Mid-2026 on:** "corrective framings":
  - "[the claim] should be treated as [speculative/symbolic] rather than [definitive]"
  - "the available information does not establish [conclusion]"
  - "should not be confused with…" (a weaker signal)

**Words to watch:** while specific details are limited/scarce; not widely available/documented/disclosed; in the provided/available sources/search results; based on available information; …does not by itself establish…

**Fix:** in the deliverable, say what is known and stop. Tell the user about the gaps in your message, outside the text.

### 4.3 Phrasal templates and placeholders
Unfilled Mad Libs blanks such as `[Your Name]`, `[Company]`, `2026-xx-xx` dates, `INSERT_SOURCE_URL_HERE`, and `example.com/source1` links. If you need the user to supply something, mark it clearly and tell them. Never leave it looking like finished text.

---

## 5. Older tells (less common in new models, still worth avoiding)

- **Promotional, travel-brochure tone (2023–2025).** Words to watch: boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array.
- **Knowledge-cutoff disclaimers.** "As of my last training update…"
- **Section summaries.** Closing "In summary", "In conclusion" or "Overall" paragraphs, or a "Conclusion" heading, that restate what came before.
- **Prompt refusals and AI self-reference.** "As an AI language model…", "I'm sorry, but…"
- **Em-dash overuse (2022–Sept 2026).** Dashes where people would use commas, parentheses or colons, often with spaces around them, used for punchy sales-style emphasis. A July 2026 study found that among current models only Claude used them more than professional writers. Newer models hard-coded against dashes now overuse commas and periods instead, which is its own tell. Aim for normal variety, not zero.
- **Abrupt cut-offs** mid-sentence.
- **Stale access dates** in citations.
- **Elegant variation.** Synonym-cycling caused by repetition penalties ("the city… the metropolis… the urban center").

---

## 6. Wikipedia-specific: markup and citations

Relevant only when the output is wikitext or an encyclopedia-style article with references.

**Markup**
- Markdown in wikitext: `**bold**`, `# Heading`, `---` dividers, `[text](url)` links, and above all text wrapped in triple-backtick code fences (often labeled `wikitext`).
- Chatbot citation artifacts such as `contentReference[oaicite:1]`, `turn0search0` and similar. These are unambiguous.
- Categories that don't exist; transclusions of templates that don't exist.

**Citations**
- Broken or invented external links.
- Invalid DOIs or ISBNs, or DOIs that resolve to unrelated papers.
- Book citations with no page numbers or URL.
- References used oddly: citing a source for a claim it doesn't contain, or one reference for an entire paragraph of unrelated claims.
- `utm_source=` tracking parameters (e.g. `utm_source=chatgpt.com`) and links to search-result pages.
- Named references declared in the reference list but never used in the body.

**Edit summaries and comments** (when writing on-wiki):
- Canned assurances of policy compliance: "ensured adherence to Wikipedia guidelines, improved neutrality, encyclopedic tone, clarity and flow".
- Procedural claims about what was "preserved", "retained", "avoided" or "ensured".
- Over-emphasis on citations: "added verified, sourced information with independent secondary sources".
- Talk about template parameter names and markup details.
- References to AfC review.
- A customer-service register: "I have carefully reviewed…", "apologies for any inconvenience this may have caused", "if there are specific issues, please let me know".

---

## 7. Not tells (don't "fix" these)

The page lists these as **ineffective** indicators. Text with these features isn't AI-like because of them, so leave them alone:

- Perfect grammar.
- A mix of casual and formal registers, or prose that is both "clinical" and "emotional".
- "Bland" or "robotic" prose.
- "Fancy", academic or formal prose.
- Transition words on their own (however, moreover…). Only density matters.
- Unsourced content.
- Bizarre wikitext, or correct wikitext.

Signs of *human* writing, per the page: text from before ChatGPT's launch (Nov 2022), an author who can explain their own editorial choices, and idiosyncratic syntax.

---

## 8. Most common tells as of late 2026

According to the page (October 2026), apart from the unambiguous artifacts, these are the most frequent signs in newly generated text:

1. Markdown where it doesn't belong.
2. AI-written edit summaries (procedural, compliance-flavored).
3. Hedging disclaimers about source availability and how sources should be used.
4. Vague expressions of connection or association.
5. Undue emphasis on identification by primary sources.
