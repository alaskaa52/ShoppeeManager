# Verification cases

All amounts are fictional SGD. The [practice sales](../owner/start.md) provide the baseline. Each row is an independent scenario unless it refers to that baseline.

## Offline calculator

- At S$40, sample rates of 10% and 5%, S$18 cost and S$2 packing and postage, expect S$34 payout and S$14 profit. A S$14 goal returns S$40.
- Reduce the price to S$20. Show a S$3 loss. Increase fixed fees by S$1 and the loss becomes S$4.
- Clear a required field or enter combined fees of 100%. Hide stale totals and explain what to fix. Reset restores the example. Confirm the calculator sends no data.
- Select FDEM’s own item with the sample inputs. Expect S$36 after fees and S$16 profit. A S$16 profit goal returns S$40. Switching back restores the partner commission.

## Practice product list

Search for a mug. Change its price, stock and photo. Check the result, switch to partner items and back, then reset. Confirm that cancelling an edit preserves the old value and a new practice item starts as a draft.

Stop selling the sample blue tote. Verify that it shows **Off sale**, order T42 is still accessible, the pencil case is still listed and a later stock edit leaves the tote off sale. Reset restores the sample.

Filter Example Shop to one item and start Holiday Mode. Both listings should pause, with T42 visible and one open order in the owner alert preview. Check that FDEM and Paper Studio remain active. Set a return date and preview the reminder. Leave it unanswered, switch shops and return. Both items should still be paused. Extend to a later date and verify the reminder updates. Remove one item during the break. Preview the new reminder and choose **Resume Sales**. Only the other item should resume. FDEM’s draft and sold-out item should keep their states across a holiday.

## Mixed orders and collections

- Check #1025 at the sample costs. Expect a S$2 loss. Add #1026 and expect S$1 profit, two stops and two parcels. A S$1 fee at each stop adds S$2 in either case. Verify invalid amounts hide totals and reset restores the example.
- Preview collection. Verify only Example Shop sees the pencil case. Report a problem, resolve it, then mark each stop ready and collected. Keep the orders separate for packing. Check that separate shipping requires confirmed labels.
- For the live bot, check FDEM-only, one partner with multiple items, FDEM plus partner, two partners and emergency reassignment. Preserve seller ownership, suppress stale instructions and limit label access to the current shipper. Recheck late or cancelled orders and conflicting courier bookings. Confirm one expense per trip, one posting per agreed fee and zero duplicate payouts on retries.

## Shipping labels

- In the offline reader, open **Orders to ship** and download the A6 practice PDF. Confirm order T42, parcel T42-01, two totes and the sample marking. Check that the download works with the standalone HTML file.
- For the planned bot, try a Shopee label, a matching email attachment and a repeat download. Expect one current label for the assigned parcel. Keep the order open until handover.
- Check an email with several labels, a split order, a replacement label and a mismatched parcel. Prevent access by another partner or a former assignee. Check a cancellation and stale buttons. Alert the owner if matching fails.

## Planned partner bot

- Start a partner holiday twice. Verify a single owner notification, partner-only scope, blocked publication and continuing shipping reminders. Simulate one failed pause and verify an immediate owner alert. Check that a delayed resume cannot undo a new pause or an individual removal.
- Check one Telegram reminder per scheduled Singapore date. Repeated delivery, no answer, a failed send, a cancelled extension and stale buttons after rescheduling must leave sales paused. Only a valid confirmation can resume eligible listings.
- Check that expired invites, unlinked accounts and other partners cannot view or change a draft, order or private document.
- Remove a partner’s own listing without approval while an edit is pending. Verify that another partner’s items stay listed and stale approvals cannot reactivate the removed product. Simulate a failed removal and check the urgent manual alert. Confirm existing orders and newly received orders remain actionable.
- Submit two photos and a variation. Retry one upload and interrupt the draft with an order alert. Resume with the same two photos, quantities and parcel details.
- Submit a new product from a returning partner. Verify that only the owner can approve it. A pending, returned or rejected submission must stay unpublished.
- Request changes, resubmit and press the previous approval button. The revised version still needs review. Approve it twice and verify a single decision. Show **Live on Shopee** only after confirming publication.
- Simulate an accepted listing with a lost response. Check for it before retrying. Verify that a manual listing can link to the same product and an edit updates the existing listing once.
- Confirm an owner product once. Route the packing task to the owner with zero FDEM commission and no partner balance. Block one partner from opening another’s item. Flag stale stock after a concurrent sale.
- Send the same ready-to-ship event twice. Only the responsible partner should see one actionable order. A payout import alone must never start dispatch.
- Confirm failed delivery, missed acknowledgement and help requests reach the owner. Recheck a cancellation before a retry. Keep a mixed order under review until the parcel mapping is known.
- Separate acknowledgement, partner handover and tracked shipment. Verify that none of these actions changes a partner’s payable balance.

## Baseline

| Input | Expected result |
| --- | --- |
| One mug, S$20 sale, S$3 fee, S$10 cost | S$17 released, S$7 own profit |
| One tote, S$100 sale, S$15 fee, 5% cut on selling price | S$85 released, S$5 shop earnings, S$80 due to partner |
| Both sales and S$3 advertising | S$102 released, S$80 partner balance, S$9 shop profit |
| Record S$30 of the S$80 payment, retry that transfer reference, then pay remaining S$50 | S$50 outstanding after retry, zero after the second distinct transfer. Profit stays S$9. |

## Seller-funded voucher

Use the [partner guide example](../owner/partners.md) with a S$100 price, S$10 voucher, S$15 Shopee fee and 5% rate. Each resolved case must reconcile to the same S$75 release.

| Agreement | Expected result |
| --- | --- |
| Default basis, partner covers voucher | S$5 shop earnings, S$70 payable |
| After-discount override for another partner who covers the voucher | S$4.50 shop earnings, S$70.50 payable. The first partner keeps the default basis. |
| Default basis, shop covers S$2 | S$5 commission less S$2 gives S$3 shop earnings and S$72 payable. Count the S$2 once. |
| Cost split unknown | Flag the allocation for review. The commission basis alone cannot determine the split. |

## Business behaviour

| Scenario | Expected result |
| --- | --- |
| 28 January order, 31 January delivery, 3 February release | Pending in January, eligible in February under the monthly schedule |
| Two partners with different cycles | Apply each schedule independently. One partner’s statement contains only their allocations. |
| Three units, S$2 per item | S$6 shop cut |
| Three lines, one agreed S$2 order cut | S$2 shop cut across the eligible order |
| Different product rate or cost takes effect | Historical inputs remain reproducible. Missing or conflicting versions prompt review. |
| S$6 materials, S$3 labour, S$1 packaging | Same S$10 unit cost as the simple method. Avoid a second packaging expense. |
| Subscription imported and receipt attached twice | One expense for the occurrence. Next period can have its own charge. |
| Shared fee, ambiguous voucher, missing cost or fractional cent without a policy | Show an unresolved amount or incomplete profit and the reason. Hold affected payouts where relevant. |
| Full or partial refund after payment | Preserve the paid statement, link the adjustment and flag unresolved recovery terms. |

## Import behaviour

- Import the same report twice, then sync the same sales. The baseline still contains two sales and S$102 released.
- Import two overlapping date ranges concurrently. Each unique release counts once. Separate legitimate adjustments on one order survive.
- Interrupt a batch before commit, then retry. Confirm that the last successful position and totals agree.
- Change a required column, submit an unknown product and supply conflicting amounts for the same event. Each problem must be traceable to its source and excluded from automatic settlement until resolved.
- Compare pending and released views before and after a late sync. The partner balance increases exactly once on release.

Record the tested version, inputs, observed results and remaining gaps in the [change history](../log.md) when these checks run. [Money rules](money.md) · [Import design](imports.md)
