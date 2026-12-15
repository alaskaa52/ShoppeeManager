# Using AI with this wiki

## Ask a question

Open the FDEM Business project in your AI assistant and point it to `wiki/index.md`. The offline reader lets you search and read on your own. For a chat without project access, provide the relevant Markdown pages.

Try these prompts with made-up amounts.

- “Use the FDEM wiki to explain my first partner statement in plain English. Show your calculation and link the page.”
- “A partner’s S$100 order was released in February and refunded in March. Which decisions do we still need before working out the next payment?”
- “Show me what is planned and what I can do today to prepare my shop records.”
- “Use the partner guide to explain how a S$5 commission can leave me with S$3 after a voucher. What do I need to agree with the partner?”

## Maintain the knowledge base

1. **Read.** Start at the [index](index.md) and follow the relevant links. Check [decisions](project/decisions.md), [sources](sources.md) and the actual implementation for the question at hand.
2. **Classify.** Distinguish an owner decision, platform evidence, a proposed design, an example and observed product behaviour. Cite the source and date. If they conflict, flag the exact conflict and keep the affected calculation open.
3. **Incorporate.** Put rules in the decision record, verified external facts in sources and technical behaviour in the matching reference. Update the associated owner task and verification case. Preserve superseded decisions with dates in the log. Use fictional data throughout.
4. **Connect.** Link new pages from the index using a single bullet under the relevant section. Link back to a related page. Keep filenames stable and use relative Markdown links. Append a dated entry to [change history](log.md) with the reason, source, impacted pages and remaining questions.
5. **Verify.** Recalculate examples, review affected links, look for stale claims and test the described steps against the released feature. Clearly mark any untested step. Regenerate the offline edition and check the changed pages, search and print preview.

## Refresh the offline copy

The browser copy is generated from the Markdown pages. It works locally without an account. Online sources require a connection. A maintainer needs Python 3.10 or newer and the `markdown-it-py` package. The initial build used version 4.0.0.

Run `python wiki/build.py` from the project folder. The builder checks that the index lists every page once and that local page links resolve. It writes `FDEM Wiki.html` next to the wiki folder. Edit the Markdown pages for content, `wiki/reader.html` for navigation, `wiki/calculator.html` for the estimate and `wiki/products.html` for the practice catalogue. Interactive examples appear before the first subheading on their pages.

Edit `wiki/collection.html` for the trip estimate and partner message preview. The builder embeds the fictional `output/pdf/FDEM-Practice-T42.pdf` so the shipping example works offline. Use synthetic details only. Test the download after rebuilding.

For a periodic review, ask “Audit the FDEM wiki for contradictions, orphan pages, stale source checks, unsupported feature claims and examples whose totals disagree. Show the evidence for each issue.”
