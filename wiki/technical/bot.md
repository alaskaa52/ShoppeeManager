# Telegram bot design

**Proposed workflow.** The owner and partners use private Telegram chats. The guide includes a [working price estimate](../partner/price.md) and a [practice product list](../owner/products.md). Live shop connections are planned. The [decision record](../project/decisions.md) identifies open policies.

## One task at a time

Offer **My products**, **Price my item**, **Add a product** and **Orders to ship**. Ask one question at a time, show units, remember the last completed step and allow back, edit, cancel and resume. A shipping alert must leave any product draft intact.

## Connect the right partner

Issue a short-lived single-use invitation tied to a partner. After the partner taps Start, validate the invite and confirm identity before linking the Telegram user and private chat IDs to the partner. Check the active link and record ownership on every action. Revoke access when a partner leaves. Confirm that a test alert was acknowledged before depending on the channel. [Telegram sources](../sources.md)

## Estimate a price

Load agreed fees for the product and show their source and date. Ask for cost, packing and postage paid by the partner, then a price or profit goal. Return estimated partner profit, payout and each deduction. Use only the chosen listing price when creating a draft. Treat private costs and target profits as calculator inputs.

The [money rules](money.md) describe the simple one-item model. Require explicit terms for vouchers, multi-item orders and other deals before estimating those cases. Keep estimates out of actual sales, released income and statements.

## Accept a product

- Keep a draft keyed by partner and product with private photo references, description, variants, stock, selling price, packed weight and dimensions, preparation time and handling details. Confirm units and validate required fields before submission.
- Group photo uploads by draft and media group. Accept supported image sizes and types, keep private originals outside the wiki and show the received count. Repeated updates must preserve one copy of each upload.
- Confirm a summary before submission. Save the submitted version as **Waiting for review** and send it to the shop owner.

## Require owner approval

Only the shop owner can approve a new partner product, request changes or reject it. Record the decision, reviewer, time and submitted version together. A correction creates a new version for review. Ignore duplicate or outdated button presses.

For an FDEM product the proposed owner confirmation also approves the current version. Route its shipping tasks to the owner and exclude partner fees and partner statements.

## Publish and update

- Publish only the current approved version when authorised. Keep one pending attempt per shop, product and version. After a timeout, reconcile against existing listings before retrying or offering the manual fallback. If publishing is unavailable, give the owner the approved listing text and photos to use in Seller Centre.
- Link the actual Shopee listing and variations to the local product and its owner. Verify it is live before notifying the submitter with its URL. Send shipping tasks only to the responsible account.
- Include existing Shopee products in **My products** after matching listing and variation identifiers. Hold uncertain ownership for owner review. Scope reads, edits and photo access to the authenticated shop and partner. An owner can switch between FDEM and partner products.
- Apply edits to the linked listing. Compare the last known version and available stock with current data before writing. On a conflict, show the latest details for review. Keep earlier orders and settlements intact.

## Stop selling

1. Authorise the partner against the affected products or variations. Immediately accept **Stop selling** for their own items without an owner review, including while another edit is pending. Scope changes to their items in a shared listing.
2. Record the removal request and disable queued publication, stale approvals and automatic relisting for the item. Issue the removal promptly. Deduplicate retries. Recheck an in-flight publication and reconcile any late success against the removal request.
3. Show **Stopping sales** until Shopee confirms the item is off sale. If access is missing, the request fails or the outcome is uncertain, alert the owner immediately with the affected listing and manual action needed. Verify the current marketplace status before showing **Off sale**.
4. Notify the owner of the removal and flag open orders for both parties, including orders that arrive during the change. Keep orders, reminders, ownership history and settlements intact. Escalate a partner’s **I need help** response immediately. A separate decision governs relisting.

## Holiday Mode

1. Use the authenticated seller identity to scope the pause to that seller’s products and variations. Record the holiday and queue the owner notification together, without waiting for approval. Include the seller, open order count and a link to outstanding tasks. Deduplicate retries.
2. Block new publication and reactivation for that seller immediately. Include listings hidden by filters and recheck pending writes. Preserve stock, individual removals, draft state and existing orders. Keep order alerts running for orders received during the pause transition.
3. Request a pause for each affected listing or variation. Verify each result against Shopee. For mixed listings, isolate only that seller’s variations. If isolation is unavailable or a pause fails, alert the owner immediately for manual action. Show any incomplete pauses separately.
4. Record the seller’s return date in Singapore time and schedule one private reminder per holiday and date revision. Starting the pause is independent of setting a date. On the due date, offer **Resume Sales** and **Extend Holiday**. If delivery fails, retry the current reminder. Keep sales paused through failures, missing dates and unanswered messages.
5. **Extend Holiday** requires a later date. Save the new date and replace the previous reminder atomically. Invalidate old callbacks and check the active seller, holiday and revision on every action. Cancelling the date change keeps the existing pause and reminder.
6. Only an explicit **Resume Sales** confirms the return. Recheck ownership, original availability, approval, stock and individual removals. Resume only eligible listings paused by that holiday. Deduplicate retries and ensure that delayed messages cannot undo a newer pause. Keep open shipping tasks active throughout.

## Choose who ships

1. Match each variation to its seller and count distinct sellers per order, including FDEM. For a single seller, route directly to that seller. For multiple sellers, suggest FDEM collection and present the [trip estimate](../owner/collection.md), stops and earliest deadline to the owner. Flag unknown ownership or an infeasible handover for review.
2. Wait for the owner’s decision. Offer separate shipping only for confirmed parcel assignments with valid labels for each sender. For collection, verify the permitted parcel arrangement, size, weight and handover timing. Give the final label to FDEM. If a partner requests emergency pickup, recheck any existing courier booking and handover status before reassigning.
3. Group compatible stops by partner, location and pickup window. Keep line quantities, parcel labels and deadlines tied to the original orders. Share only each partner’s own pickup time, order references and items. A collection task carries no buyer label. Ask partners to mark ready or report a problem. Escalate a problem to the owner and recheck deadlines.
4. Record collection against each order line. Check that every required line for a parcel is present before final packing. The owner confirms courier handover separately. If a plan changes, invalidate previous tasks and label access, notify affected sellers and preserve any recorded handovers. Reconcile cancellations against each affected customer order. Deduplicate retries by plan version and task.

## Download a shipping label

The [partner guide](../partner/ship.md) shows the proposed experience. Use the same path for FDEM’s own parcels.

1. Prefer an authorised Shopee shipping document when available. The proposed second source is a dedicated email folder or forwarding address for trusted label messages. Extract the original PDF attachment. For a link, verify the provider and retrieve it only through an authorised connection. Both sources require testing with this shop.
2. Match shop, order, parcel or tracking reference and current seller assignment. Require an unambiguous match. A batch PDF must be separated and verified parcel by parcel before release. Hold unmatched, stale or conflicting documents for the owner to check. Offer a manual attachment to the correct parcel if needed.
3. Track the source document ID, file fingerprint and current version per parcel. Reuse an identical document received from both sources. Store the original privately and preserve its dimensions, barcode and print quality. Keep real labels and buyer details outside the wiki.
4. In the assigned seller’s private chat, show **Waiting for label** until a match is ready. Then enable **Download Shipping Label** and notify the seller. Recheck seller access, assignment, cancellation and current document version on every download. Invalidate previous buttons after replacement, reassignment or cancellation. Alert the seller if a printed copy needs replacing.
5. A second download returns the current label for the same parcel. Keep shipment booking, printing, handover and financial release independent. Escalate missing labels before the shipping deadline.

## Route orders separately from payments

1. Use fresh, verified order status and a dispatch deadline from Shopee or owner confirmation in Seller Centre. The owner needs a manual alert path while direct access is pending. A released-income import cannot trigger a shipping alert.
2. Resolve the fulfilment plan first. A direct single-seller packing alert may precede the label. For mixed orders use the owner’s confirmed plan. Route missing deadlines and stale status to the owner. Recheck cancellation before dispatch.
3. Store each task with its plan version, order lines, assignee and action (prepare for collection or ship). Queue the alert with the task in the same transaction. Deduplicate source updates, outbound attempts and button callbacks. Show only the assigned items, variations, quantities, references and applicable local deadline. Restrict shipping data to the assigned shipper.
4. Track queued, sent, acknowledged, help requested, handover reported and carrier confirmed separately. A Telegram send response shows that Telegram accepted the message. Require explicit acknowledgement to know the partner has seen it.
5. Retry temporary failures with limits and recheck the current state before each attempt. Escalate a blocked chat, unlinked partner, overdue reply, missing handover or help request to the owner. Let partners retrieve open tasks. Confirm reminder timing with the owner.
6. On changes, invalidate stale buttons and notify only the affected partners. On cancellation, stop reminders and escalate any parcel already handed over. A partner’s handover report never creates a Shopee shipment or triggers a financial release.

See [verification cases](checks.md) and [order import requirements](imports.md). Direct order access, carrier support, the label handoff and multi-origin eligibility for this shop require verification.
