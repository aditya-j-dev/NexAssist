# NexBank Fixed and Recurring Deposits

**Document ID:** NEX-PUB-003  
**Audience:** prospective and existing retail customers  
**Version:** 1.0.0  
**Publication status:** pending review — not eligible for customer retrieval  
**Effective date:** 14 November 2026  
**Applicable products:** NexBank Fixed Deposit, NexBank Recurring Deposit

## NEX-PUB-003-S01: Fixed deposits

A fixed deposit (FD) places a lump sum for a selected term. In the proposed app, a customer selects **Save > Fixed deposit**, enters the deposit amount and term, chooses a maturity instruction, reviews the rate and maturity value displayed in the secure flow, and confirms. The rate that applies is the rate displayed and accepted at booking, not a later general rate card. An FD is created only after funds are received and the app confirms a deposit reference.

The fictional NexBank sandbox example for a 365-day regular resident-individual FD is 6.75% per annum, compounded quarterly (`RATE-FD-REGULAR-12M`). The proposed senior-citizen example is 7.00% per annum for an eligible individual aged 60 or older at booking (`RATE-FD-SENIOR-12M`). These sandbox rates apply through 15 May 2027. Individual bookings use the rate shown at confirmation. If the current rate record is expired, missing, or does not match the booking flow, NexAssist must not state a rate.

## NEX-PUB-003-S02: Recurring deposits

A recurring deposit (RD) lets a customer make regular instalments over a selected term. In **Save > Recurring deposit**, the customer chooses the monthly instalment, term, funding account, and maturity instruction. The customer must keep enough available funds in the selected funding account on the displayed collection date. NexBank will show whether a missed instalment can be made up, whether a charge applies, and the updated maturity value before confirmation; those rules are not yet approved for this pack.

The fictional NexBank sandbox example for a 12-month RD is 6.50% per annum, compounded quarterly (`RATE-RD-12M`). It applies only to the stated scope in the authoritative rate record. The app's accepted booking confirmation controls the rate for an individual deposit.

## NEX-PUB-003-S03: Interest, maturity, renewal, and early withdrawal

Interest calculation, credit frequency, tax treatment, and maturity value are shown before booking and in the deposit confirmation. At maturity, the customer should choose from the available maturity instructions, such as crediting an eligible linked account or renewing; NexBank must not assume an instruction that has not been approved and shown to the customer. A renewal creates a new booking at the rate and terms displayed at renewal.

An early withdrawal may change the interest paid and may carry a penalty. This project has no approved penalty schedule or product rule. NexAssist may explain that a customer should open the signed-in deposit details, select **Close early** if available, and review the actual interest adjustment and amount before confirming. It must not estimate an early-withdrawal amount.

## NEX-PUB-003-S04: What a customer needs and support boundary

To book or manage a deposit, a customer needs an eligible signed-in account, available funds for the selected instruction, and any required verification. Chat can explain general terms and locate the current approved rate record. It cannot create, renew, close, or quote a customer-specific deposit. For a missing or stale rate, it must say that the current rate is unavailable, direct the customer to the secure deposit flow, and offer support rather than inventing a number.
