# Sources and evidence

Reviewed 15 December 2026. The wiki uses the owner’s decisions for business rules, published guidance for Shopee features and worked examples to explain calculations.

## Owner interview

The project conversation on 15 December 2026 supplies the [decision record](project/decisions.md). Q1–Q5 cover partner arrangements and release timing, Q6–Q8 cover products and expenses, and Q9–Q10 cover Singapore and hybrid automation. In Q11 the owner selected a configurable discount basis with the pre-discount default and clarified that partners absorb most costs. The exact voucher split remains open. The partner arrangements are untested and all example amounts are fictional.

The owner subsequently prioritised simplicity, partner pricing, photo submissions and alerts for partners who pack and ship their own orders. Telegram is the preferred interface. In Q13 the owner chose B, requiring owner approval for every new partner product. In Q14 the owner chose C, automatic publishing with a manual fallback, and requested the same automation for FDEM items plus an overview for editing existing products. Live listing access still needs verification.

In Q15 the owner explicitly allowed partners to remove their own products without approval because of the risk of missed deliveries. The design uses **Stop selling** to take the listing off sale while retaining order and payment records. The shop’s access to automatic removal still needs verification.

In Q16 the owner requested Holiday Mode for partners, with immediate activation, an owner notification and continued handling of open orders. In Q17 the owner chose C, a return-date reminder with explicit confirmation to resume sales or an option to extend the holiday. The preview uses Singapore dates. Live Telegram reminders and pausing individual sellers through Shopee require testing.

In Q18 the owner asked for partner self-printing with labels retrieved from Shopee or email. The proposed design checks Shopee first. The A6 example is fictional and illustrates the download step.

In Q19 the owner chose hybrid fulfilment. The bot should recommend collection for mixed orders and let the owner decide. Trip grouping, emergency pickup and cost estimates are part of the plan. The preview uses fictional stops, amounts and times. The fee policy and live parcel capabilities remain open.

## Telegram and shipping alerts

A partner must initiate a private chat before receiving bot messages. A start link can carry an invitation reference. Telegram documents receiving photos and using buttons for responses. [Bot introduction](https://core.telegram.org/bots) · [Start links](https://core.telegram.org/bots/features#deep-linking) · [Message fields](https://core.telegram.org/bots/api#message) · [Inline buttons](https://core.telegram.org/bots/api#inlinekeyboardbutton)

Packed weight and dimensions matter for some delivery methods. Shopee describes separate tracking for certain split parcels. Verify the actual seller account, supported locations, carrier rules and label process before sending separate instructions for a mixed order. [Shopee Singapore shipping guidance](https://help.shopee.sg/portal/4/article/76690) · [Shopee Singapore split parcels](https://help.shopee.sg/portal/4/article/76563)

## Shipping documents

Shopee describes printing waybills from the desktop order list or order details. Its packing guide recommends checking each waybill against the order. Telegram documents sending files through a bot. [Shopee seller permissions, page 43](https://mms.file.susercontent.com/api/v4/11195002/mms/sg-11195002-bmlg5-msy00r5oe2h513?app_type=shopee#page=43) · [Shopee packaging guide, page 33](https://mms.file.susercontent.com/api/v4/11195002/mms/sg-11195002-bmlg2-msxzz7zug6q0ba?app_type=shopee#page=33) · [Telegram document delivery](https://core.telegram.org/bots/api#senddocument)

Test direct retrieval permissions for the shop and check whether actual label emails carry a PDF or a link. Verify parcel identifiers and timing before enabling automatic delivery.

## Shopee income downloads

Shopee’s sub-account guide describes permission to view income and download statements or income CSV files. See the permissions glossary on page 45. [Shopee sub-account guide](https://mms.file.susercontent.com/api/v4/11195002/mms/sg-11195002-bmlg5-msy00r5oe2h513?app_type=shopee#page=45)

A third-party walkthrough describes the release-date filter and export under Finance → My Income. It provides the starting point for [checking income](owner/income.md). Verify the exact labels and file contents in the owner’s Singapore account. [SiteGiant export walkthrough](https://support.sitegiant.com/knowledge-base/how-to-retrieve-income-statement-from-marketplaces/)

## Direct access

Shopee Open Platform is the intended route to investigate. A Singapore integration overview highlights the need to check application access and shop authorisation. The official portal could not be inspected in this review. The owner’s eligibility, permitted data, costs and connection behaviour remain unverified. [Singapore integration overview](https://www.tva.sg/tools/marketplace-radar/shopee-sg) · [Shopee Open Platform](https://open.shopee.com/)

## Evidence still needed

- A redacted Singapore income export and corresponding order details to identify transaction keys, line-level coverage, signs, dates and adjustments.
- A comparison of the same released sale from an export and an authorised connection before automatic reconciliation is treated as working.
- A sample partner agreement with fictional amounts covering discounts, refunds and shared charges to settle the [open money rules](project/decisions.md).

Record the source, date, scope and verification result here as evidence arrives. Keep private originals outside the wiki. [Maintenance instructions](maintain.md)
