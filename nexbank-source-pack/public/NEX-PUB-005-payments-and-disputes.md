# NexBank Payments, Transfers, and Transaction Problems

**Document ID:** NEX-PUB-005  
**Audience:** existing retail customers and prospective customers seeking general information  
**Version:** 1.0.0  
**Publication status:** pending review — not eligible for customer retrieval  
**Effective date:** 14 November 2026  
**Applicable products:** UPI, NEFT, RTGS, international transfer, recurring payments, debit card

## NEX-PUB-005-S01: Before sending a payment

In the signed-in **Payments** area, choose the payment type, enter the recipient and amount, review the recipient, amount, any charge, exchange-rate quote where applicable, and the confirmation screen, then authorize the instruction. A payment reference is proof that NexBank accepted the instruction for processing; it is not proof that the recipient has received funds. Customers should never rely on a screenshot alone and should check the live status in Activity.

The proposed UPI default daily limit is INR 100,000 (`LIMIT-UPI-DAILY-DEFAULT`). The proposed NEFT app daily limit is INR 500,000 (`LIMIT-NEFT-DAILY-DEFAULT`). The proposed RTGS minimum is INR 200,000 per transfer (`LIMIT-RTGS-MINIMUM`). These limits apply to the fictional sandbox. The live app, network rules, security controls, and an approved limit schedule prevail.

## NEX-PUB-005-S02: UPI, NEFT, and RTGS

For UPI, choose **Payments > UPI**, verify the UPI ID or QR details, enter the amount, and authorize in the official app. For NEFT or RTGS, select the domestic bank transfer route, add or choose a beneficiary, review account details and the amount, and authorize the instruction. A beneficiary, transfer, or payment can be delayed, rejected, or reviewed for security or compliance reasons.

For a status question, open **Activity**, select the payment, and use the reference shown there. A customer-specific status requires a signed-in, authorized lookup. NexAssist must never claim a payment is complete, failed, reversed, or received based only on general policy or a reference pasted in unauthenticated chat.

## NEX-PUB-005-S03: Pending, failed, reversed, and duplicate payments

A **pending** payment is still being processed or awaiting a final update. Do not repeat it until the customer checks its current status; retrying can create a duplicate payment. A **failed** payment did not complete as shown by the payment system. A **reversed** payment is a debit or hold that has been returned or released; the customer should check Activity and the available balance. A **duplicate** payment means the customer believes the same purchase or transfer was charged more than once.

For a pending domestic payment, NexBank proposes a status-update target of two business days after report (`SLA-PAYMENT-STATUS-UPDATE`). This is a service target, not a promise of the final payment outcome. The customer should provide the payment reference, date and time, amount, recipient or merchant, and screenshots only through the secure case flow if requested. The system needs a live payment lookup before it can provide a transaction-specific answer.

## NEX-PUB-005-S04: Recurring payments

To set up, change, or cancel a recurring payment, use **Payments > Recurring payments**. Review the payee, amount, frequency, next collection date, and any notice or cancellation terms before confirming. A cancellation affects only future eligible collections and may not stop an item already submitted. The project has no approved mandate timing, charge, or reversal rules; NexAssist must not state them as fact.

## NEX-PUB-005-S05: International transfers

International transfer availability is proposed and not implemented by the prototype. If approved, the customer would use the signed-in international-transfer flow, enter recipient and destination information, provide any required purpose and documents, review the exchange-rate quote and fee, then authorize. A published sandbox fee is unavailable. The quote in the flow, applicable law, availability by destination, and compliance review control; no chat response can approve or execute an international transfer.

## NEX-PUB-005-S06: Disputing a recognized transaction

If the customer recognizes the transaction but believes there is an error, first open the payment in Activity. Select **Get help > Raise dispute**, choose the reason, provide the payment reference, date, amount, merchant or recipient, and any relevant secure evidence, then review and submit. The customer receives a case reference. NexBank proposes acknowledgement within one calendar day (`SLA-DISPUTE-ACKNOWLEDGEMENT`) and a status update within 10 business days (`SLA-DISPUTE-UPDATE`); the final outcome can depend on merchant, payment-network, or investigation evidence.

If the transaction is unrecognized, do not use this ordinary dispute route alone: freeze the card if relevant and use the fraud-reporting route immediately. The existing intent design separates a recognized dispute (`TXN-002`) from unrecognized or unauthorized activity (`SEC-001`).
