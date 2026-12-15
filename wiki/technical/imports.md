# Imports and sync

**Proposed contract.** Both input paths feed the same order and payment records. Direct access, official field names, available identifiers and the export layout for this shop still need verification. [Evidence and limits](../sources.md)

## Inputs to verify

| Input | Information needed |
| --- | --- |
| Orders | Shop and order identifiers, source line identity, listing and variation IDs, product code, quantity, price, discounts, status and dates |
| Shipping | Current fulfilment status and update time, ship-by deadline with timezone, parcel and line mapping, carrier and tracking state for [partner alerts](bot.md) |
| Shipping labels | Authorised Shopee document or email attachment, shop, order, parcel and tracking references, assigned seller, document version, fingerprint and private file reference |
| Released income | Order link, event or transaction ID when available, release timestamp, signed fees, shipping, subsidies, adjustments, currency and amount released |
| Refunds and reversals | Reference to original order or line, adjustment ID, event date, refund and fee changes |
| Shop records | Product owner, cost or agreement versions, schedules, expenses and transfers |

An income export may need a companion order report for item-level detail. Use a redacted sample to verify headers, formatting, timezone, signs, identifiers and whether each row represents a line, an order or an event. Preserve identifiers as text. Reject incompatible currency or malformed required fields with a row-level reason.

## One path for both sources

1. Stage each file or sync page with shop, source, covered interval and receipt time. Use a file hash to recognise identical uploads. Different files may overlap.
2. Parse into common records and preserve source references. Use stable shop + order + line identities for items and shop + release or adjustment identity for money. A repeated product or order ID alone cannot identify a payment.
3. Match existing records across sources. Link both observations to one event when identity is reliable. If source identifiers differ, use verified cross-references. Route ambiguous matches, altered amounts or missing keys to review.
4. Preview new, already matched and unresolved rows. Reconcile signed totals against the source for the same release window. Keep unmatched funds visible outside partner statements.
5. Commit validated changes atomically with uniqueness constraints. Attach corrections as linked revisions or adjustments. Persist progress only after the batch is durable.
6. Re-run matching after missing product details arrive. Recalculate affected open entries and preserve issued statements. Report coverage, exceptions and the last successful update.

## Recovery

| Failure | Expected behaviour |
| --- | --- |
| Upload overlaps a previous report | Match per event and add only genuinely new payments |
| Sync resumes after manual upload | Attach the sync observation to the existing event. Check totals after overlap. |
| Network or authorisation failure | Show stale coverage, offer an upload for the gap and resume from the last committed position after recovery |
| Repeated page or interrupted write | Retry safely using stored event identities. Avoid advancing past a failed page. |
| Schema change or ambiguous date | Quarantine affected rows with the source location. Keep last verified figures accessible. |
| Late refund | Link a separate adjustment to the original sale and flag any paid statement |

## Before enabling automatic updates

Verify current application eligibility and shop authorisation, order and payment access, historical coverage, pagination, rate limits, token renewal and revocation in Shopee’s portal. Record verified details and dates in [sources](../sources.md). Compare the same orders and released totals through both paths. Keep credentials and personal fields out of examples and logs.

[System design](design.md) · [Verification cases](checks.md) · [Owner fallback guide](../owner/income.md)
