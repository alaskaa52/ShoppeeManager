# System design

**Proposed design.** The offline guide includes a working one-item price estimate. The live Telegram bot, accounting application, database and Shopee connection are future work. The [owner decisions](../project/decisions.md) define the requirements.

## Before payment

The [partner workflow](bot.md) handles price estimates, product submissions and shipping alerts. Resolve the variation owner and parcel before asking a partner to dispatch. Use the latest order status for fulfilment and separate release events for partner statements. A pricing estimate, product draft or shipping confirmation creates no financial entry.

## Follow a sale

1. **Collect** order lines and released income through [file import or automatic sync](imports.md). Preserve source identities and timestamps.
2. **Match** each product variation to the shop or a partner. Attach the cost or agreement version relevant to that sale. Send unknown matches to review.
3. **Calculate** the separate amounts for the shop and each partner using the [money rules](money.md). Reconcile each release to Shopee’s total.
4. **Report** pending sales, released earnings, expenses, profit and outstanding partner balances. Display the last successful update and any unresolved entries affecting a total.
5. **Settle** eligible amounts into a partner statement. Record external transfers against that statement. Keep historical statements reproducible after corrections.

## Minimum records

These records describe the information each feature needs. Scope each business record to its shop. Store money as integer SGD cents and rates with exact decimal precision. Keep source offsets and use Asia/Singapore for proposed local reporting boundaries.

| Record | Data and relationship |
| --- | --- |
| Shop and partner | Shop ID, market, currency, partner ID, schedule and effective dates |
| Product variation | Shop listing and variation identifiers, seller code, product owner and dated ownership history |
| Agreement version | Partner, optional product, method, recipient, rate or amount, pre- or post-discount basis, cost shares by category, fee rule, effective interval and schedule |
| Cost version | Product variation, effective interval, one total or component list and computed unit cost |
| Import and source record | Source, time range, fingerprint, status, original identifiers, row references and validation outcome |
| Order and line | Shop order ID, source line identity, variation, quantity, price components, status and event times |
| Fulfilment plan | Order, version, owner’s choice, line assignments, parcel references, dispatch deadline and responsible shipper |
| Collection trip and stop | Trip ID, partner, pickup location and time, linked order lines, quantities, readiness, handover, agreed fee and trip expense reference |
| Release or adjustment | Stable source event identity, order link, type, signed components, net cents and release time |
| Allocation | Event and line links, owner, applicable versions, inputs, calculated amounts, unresolved amount and reason |
| Expense | Category, amount, date, optional recurrence occurrence and private receipt reference |
| Statement and transfer | Partner, period, included allocation IDs, frozen totals, transfer reference, date and amount applied |
| Review history | Source record, reason, resolution, actor and time. Link corrections back to the original entry. |

## Boundaries that protect the figures

- A single order can contain many owners and multiple release or refund events. Each release allocation can contribute to only one active partner settlement.
- Eligibility depends on released funds and a resolved allocation. Calculate the outstanding balance from recorded transfers. A successful transfer changes that balance and leaves profit intact.
- Store the resolved inputs and rule versions on calculated lines. Apply later changes prospectively unless an explicit correction is recorded. Preserve issued statements with linked adjustments.
- Use a transaction for each posting and its allocations. Enforce unique event and transfer identities in storage so concurrent retries cannot double post.
- Keep access credentials on the server in protected storage. Limit report fields to what reconciliation needs. Keep receipts and imports private, check shop ownership on reads and writes, and scope statement exports to a single partner.

## Build and verify in stages

1. Validate an actual redacted SG report layout, then import a practice batch with known totals. Test overlap and review handling.
2. Add product matching, versioned rules, expense tracking, statements and a monthly view. Reproduce the [worked example](../owner/start.md).
3. Verify direct access for this shop. Compare synced data with the same export and test recovery after a gap before relying on unattended updates.

Use the [verification cases](checks.md) for each stage. When a feature ships, add its real entry point, setup, storage changes and recovery instructions here and update the relevant owner page.
