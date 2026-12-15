# What we agreed

**Source** — Owner interview, 15 December 2026. The owner confirmed option D for automation after discussing the difference between automatic syncing and having a report backup. The collaboration model is still untested. These decisions describe the intended tracker.

## Confirmed requirements

| Interview | Decision |
| --- | --- |
| Q1 | Support different partner deals, including commission, a fixed payment to the partner and profit sharing. |
| Q2 | Partners absorb Shopee fees on their products. Your cut stays separate from those fees. |
| Q3 | Configure your cut by partner or product. Support a percentage of selling price, a fixed amount per item or a fixed amount per order. Percentage is the suggested default method. No actual rate has been set. |
| Q4 | Configure payment schedules per partner, monthly by default. Prepare itemised statements with sales, quantities, deductions, returns, refunds, your cut, amount due and payment status. You transfer the money and record payment. |
| Q5 | Include partner earnings when Shopee releases the money. Show pending and released amounts separately. |
| Q6 | Track the shop’s own products, purchased or made, alongside partner products. Show own-product profit, partner earnings for the shop and combined profit after expenses. |
| Q7 | Choose either one cost or detailed components per product. Keep the cost history for previous sales. |
| Q8 | Include one-off and recurring business expenses with receipt uploads. |
| Q9 | Start with Shopee Singapore and Singapore dollars. |
| Q10 | Use automatic syncing for ordinary updates and report uploads for gaps or unavailable access. Begin with reports while checking direct access. |
| Q11 | Set the percentage commission basis per partner. Use the price before seller-funded discounts by default, with an after-discount option. Partners cover most costs on their products, including all their Shopee fees under Q2. Record any shop contribution separately. |
| Q13 | Every new partner product needs your [approval](../owner/orders.md) before it can go live on Shopee. You can approve it, ask for changes or reject it. |
| Q14 | Publish approved products automatically when the shop connection allows it. Prepare the photos and listing details for manual publishing if needed. Include FDEM’s own products. |
| Q15 | Partners can [stop selling](../owner/products.md) their own products immediately without owner approval. This lets them act quickly when they cannot ship. Keep existing orders visible for follow-up. |
| Q16 | Partners can start [Holiday Mode](../owner/products.md) immediately without approval to pause all their products. Notify the owner and keep existing orders and shipping reminders active. Other sellers can keep taking orders. |
| Q17 | On the chosen return date, remind the seller in Telegram. Only **Resume Sales** reopens eligible items. **Extend Holiday** sets a later reminder. No reply keeps sales paused. |
| Q18 | Partners [download and print labels](../partner/ship.md) for parcels they ship. Retrieve the official label from Shopee or email and match it to the assigned parcel. |
| Q19 | Identify mixed orders automatically and recommend [FDEM collection](../owner/collection.md). The owner chooses collection or separate shipping when supported. Single-seller orders ship directly. Allow emergency pickup, grouped trips, a cost estimate and agreed collection fees. |

## Your own products

Use the same pricing, photo submission, publishing and order reminders for items you sell yourself. The proposed flow lets you confirm your own listing once. Your items carry no partner commission or partner payout.

The owner requested a [My products](../owner/products.md) page to see and edit existing products. The guide includes a practice version with a **Stop selling** button.

## What partners need

The owner prefers a private Telegram bot with short prompts and familiar buttons. Keep technical details in the project notes.

- **Price my item.** Show a partner what they would earn after fees, commission, product cost, packing and postage. The [practice calculator](../partner/price.md) also suggests a price for a profit goal.
- **Add a product.** Let partners send photos and the [details needed to list, process and ship the item](../partner/product.md).
- **Orders to ship.** Partners ship their own parcels or prepare items for FDEM pickup. [Example alerts](../partner/ship.md)

The owner confirmed who packs and ships. Q12 about the cost of those tasks is still open. The calculator uses amounts entered by the partner for each estimate.

## Why keep the upload option?

If a sync fails near payday, the owner can still check released payments using an export. Supporting both paths adds matching work. An upload and a later sync that describe the same release must produce one financial entry. [Import design](../technical/imports.md)

## Questions that change the numbers

These need a decision before the affected calculation can run automatically. Keep unresolved cases visible.

1. **Promotion costs.** What share of a seller-funded voucher should the partner cover by default? Which other costs does the shop share? How should Shopee-funded vouchers, shipping and subsidies affect the calculation? [Voucher examples](../owner/partners.md)
2. **Shared orders.** How should one order fee or a fixed commission be shared between owners? Which rule wins when a product exception and an order rule overlap?
3. **Refunds.** Does the shop return its cut on a full or partial refund? What happens to fees retained by Shopee, negative balances and amounts already paid?
4. **Other deals.** How do fixed partner payments account for fees? Which costs enter profit sharing and who carries a loss?
5. **Dates.** Which date sets the rate, cost and own-product profit period? Which day ends each partner’s cycle? How should late corrections appear?
6. **Cost changes.** How should old and new stock with different purchase prices be costed if they sell together?

## Product choices still open

Confirm the collection fee policy, how to put individually removed items back on sale and the remaining edit permissions. The proposed rules allow stock updates directly and ask the owner to review prices, photos, descriptions and shipping dimensions. Decide who books courier pickup or drop-off and when to follow up on unanswered alerts. Confirm access to statements, required history, expected order volume, backup and retention needs, hosting and budget.

[Shop owner example](../owner/start.md) · [Source checks](../sources.md) · [System design](../technical/design.md)
