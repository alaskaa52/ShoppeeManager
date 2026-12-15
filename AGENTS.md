# FDEM Business

Start at [the wiki index](wiki/index.md). The tracker is in planning. Read [owner decisions](wiki/project/decisions.md) before changing requirements or calculations. Treat examples as fictional and open questions as unresolved.

- For owner or partner questions, use the matching guide in the index. Prioritise plain language, one action at a time and examples in SGD. The offline calculator and [sample product editor](wiki/owner/products.md) are usable. The [Telegram bot](wiki/technical/bot.md) and live Shopee connection are planned.
- For implementation, read [system design](wiki/technical/design.md), then [money rules](wiki/technical/money.md) for totals or [imports](wiki/technical/imports.md) for Shopee data. Use the [verification cases](wiki/technical/checks.md) to check the affected flows.
- When the owner supplies a new decision, a source changes or a feature ships, follow [wiki maintenance](wiki/maintain.md) in the same change. Update affected guides, record evidence, append to the log and regenerate the offline edition.
- Keep private exports, receipts, customer details, tokens and actual payment references outside this wiki and repository. Use invented examples.

The editable pages live in `wiki/`. Generate the local reader with `python wiki/build.py` from the project root. Edit the Markdown or reader template at source.
