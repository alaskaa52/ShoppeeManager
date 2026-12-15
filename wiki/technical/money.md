# Money rules

**Scope** — Internal profit tracking in SGD. The [owner decisions](../project/decisions.md) set the business rules. The formulas below cover simple sales with known allocations. Complex cases remain under review until their terms are settled.

## Partner price estimate

The [offline calculator](../partner/price.md) in the HTML reader covers one item sold on its own without discounts. Sample fees of 10% for Shopee and 5% for FDEM are fictional. The user can change both percentages and enter fixed fees. For a fixed-only commission, set FDEM’s percentage to zero and include the agreed amount once in fixed fees.

- Estimated payout = selling price − estimated Shopee fees − FDEM commission − fixed fees.
- Seller profit = payout − item cost − packing and postage paid by the seller. Count only costs outside the preceding deductions. For FDEM-owned items, set FDEM commission to zero in both pricing modes and exclude any fixed internal cut from the fees entered.
- Suggested price = (desired profit + item cost + packing and postage + fixed fees) divided by the share remaining after both percentages. Round up to cents and increase if the rounded charges would miss the goal.

The example rounds each percentage charge to the nearest cent, with halves rounded up. Keep the estimate separate from actual settlement, where the release and recorded deductions govern. A price quote has no effect on a partner balance.

## Collection estimates

[Plan a collection](../owner/collection.md) estimates the shop’s earnings from the selected orders. Add commissions, own-product profit before trip costs and agreed collection fees. Subtract travel once per trip and packing once per final parcel. Use the current trip estimate when adding stops changes the travel cost.

The example uses two partner visits, a S$6 trip, S$1 packing per order and zero fees. Order #1025 earns S$5 commission, leaving a S$2 loss. Adding #1026 contributes S$2 commission and S$2 own-product profit. S$9 earnings less S$6 travel and S$2 packing leaves S$1. The estimate covers the entered costs only.

Fee inputs are optional scenarios. The charging policy is open. Only an agreed fee can reduce a partner’s balance. Record it once on the partner statement and once as the corresponding shop earnings in the same transaction. Keep the original Shopee release intact. Record actual trip costs once, reconcile receipts to those entries and preserve the original transaction on retries. Planning, marking ready and collecting products create no payout.

## Keep three totals distinct

| Total | Meaning |
| --- | --- |
| Released income | Amount Shopee actually released for the selected events, including signed adjustments |
| Partner balance | Partner earnings allocated to released events, plus agreed adjustments, less confirmed transfers |
| Shop profit | Own-product profit + shop earnings from partner sales − general business expenses for the selected period |

For each release, check that **shop proceeds before own costs + partner amounts before transfers + unresolved amount = actual released amount**. Report unresolved amounts separately. A mismatch needs investigation even if rounding seems likely.

## Simple sales

Use line totals for the quantity sold. In the examples the only deduction is a known Shopee fee. Read actual fees from the source. All rates and amounts here are fictional.

| Method | Calculation | Example |
| --- | --- | --- |
| Own product | Net amount allocated to shop line − units × historical unit cost | S$17 − 1 × S$10 = S$7 profit |
| Percentage commission | Agreed selling price base × rate | S$100 × 5% = S$5 for shop |
| Fixed cut per item | Units × cut per unit | 3 × S$2 = S$6 for shop |
| Fixed cut per order | Apply once to each qualifying order under the agreement | One S$3 cut on a three-line order = S$3 for shop |
| Partner amount on a commission deal | Net release allocated to partner goods − shop cut | S$85 − S$5 = S$80 for partner |

**Fee check.** The S$85 already includes the S$15 deduction on the S$100 tote. The shop earns S$5 on the agreed selling price. Subtracting S$15 again or calculating 5% of S$85 would give the wrong result for this example.

**Other arrangements.** Store who receives a fixed amount. For a fixed partner payment, calculate the partner’s entitlement under its explicit fee terms and assign the residual to the shop. For profit sharing, record the agreed cost base, split, fee treatment and loss policy. Hold these deals for review until their terms preserve the owner’s partner-fee rule.

## Seller-funded vouchers

Apply [Q11](../project/decisions.md) per partner for percentage deals. Keep the commission basis independent of the voucher cost split. Separate the seller-funded portion from platform funding. Flag unclear funding or missing cost shares for review.

1. Calculate commission on the price before the seller-funded discount by default. If the partner uses the discounted price, subtract the eligible discount once when calculating the base. Fixed cuts retain their agreed amount.
2. For a voucher already deducted from the released amount, shop earnings equal commission less the shop’s agreed contribution. The partner covers the remaining voucher amount and the full Shopee fee on their item.
3. Partner amount equals the actual allocated release less shop earnings. Store the gross commission, each party’s contribution and net earnings so a statement can explain the result. Exclude the same contribution from general expenses.

See the [three voucher examples](../owner/partners.md) for a S$75 release.

## Historical and period handling

- Match a sale to one ownership record and one applicable agreement or cost version. A proposed product exception takes priority over the partner default where unambiguous. Flag conflicting rules.
- Keep a pending estimate outside payable totals. Use the release instant for the partner period. Proposed month boundaries run from local midnight on the first up to, but excluding, the start of the next month.
- For partial releases preserve the unpaid remainder. Avoid charging a fixed commission again on subsequent releases. Hold the split for review until the allocation method is agreed.
- For refunds, preserve the source adjustment, refunded item, returned fees, original allocation and prior settlement. Apply a linked correction only once the clawback terms are known.
- Calculate with exact decimals until allocation. Document the rounding rule before posting fractional cents. Preserve every source cent and keep any unassigned remainder visible.
- Recognise each expense once. Deduplicate recurring occurrences by series and period. A receipt supports the expense. A missing cost requires a review flag.

## End-to-end check

The [practice month](../owner/profit.md) has S$102 released, S$80 allocated to the partner, S$10 own-product cost and S$3 advertising. Shop profit is **S$9**. A confirmed S$30 transfer reduces the outstanding partner balance to S$50. The same month still shows S$9 profit.

[Check more cases](checks.md) · [Review unresolved decisions](../project/decisions.md)
