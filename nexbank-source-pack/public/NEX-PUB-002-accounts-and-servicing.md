# NexBank Accounts and Servicing Guide

**Document ID:** NEX-PUB-002  
**Audience:** prospective and existing retail customers  
**Version:** 1.0.0  
**Publication status:** pending review — not eligible for customer retrieval  
**Effective date:** 14 November 2026  
**Applicable products:** NexBank Everyday Savings Account, digital banking

## NEX-PUB-002-S01: Eligibility and opening an account

The proposed Everyday Savings Account is for resident individuals aged 18 or older who can complete NexBank's identity, address, tax-status, and risk checks. A customer begins in the NexBank app, selects **Open account**, provides the requested information and documents, completes the permitted KYC journey, and accepts the account terms. An application can be declined, paused, or referred for review; submitting an application does not guarantee an account.

For a complete application, NexBank proposes a review target of two business days (`SLA-ACCOUNT-OPENING-REVIEW`). We will ask the customer through the official app if information is missing. Do not send identity documents, passwords, or OTPs in chat. KYC evidence and eligibility rules require compliance approval before launch.

## NEX-PUB-002-S02: Balance and available funds

After sign-in, open **Accounts** and select the account to view the current balance and available balance. The available balance can be lower because of pending card authorisations, payment holds, or an amount reserved for a completed instruction. A chat answer cannot view a customer's balance. It must use an authorized, authenticated balance service or direct the customer to Accounts.

## NEX-PUB-002-S03: Statements

In the proposed app, select **Accounts > Statements**, choose an account, period, and PDF or CSV format, then confirm the secure request. Statements show posted activity for the selected period; a pending transaction can change before it posts. Customers should use the signed-in service for a statement, not send account numbers or statement files to chat. The prototype currently supports only a synthetic prompt for this workflow, so production delivery, retention, and format availability still need approval.

## NEX-PUB-002-S04: Changing contact details or mailing address

To change a phone number or email address, sign in and select **Profile > Contact details**. Enter the new value and complete the verification shown in the app. To change a mailing address, use **Profile > Address**, enter the new address, and upload any document requested only through the secure upload page. A request may remain pending while NexBank verifies it. A customer needs the new detail and, if requested, a valid supporting document. Chat can explain the route but cannot change a profile.

## NEX-PUB-002-S05: Nominee and account-plan changes

For a nominee, use **Account settings > Nominee**, provide the nominee's requested details and relationship, review the declaration, and complete the required verification. A nominee request may require full KYC or additional documentation. For an account-plan change, use **Account settings > Plan** to compare the displayed features and terms and confirm only after reviewing them. Current plan availability, account types, and nominee process are proposed and require product and legal approval.

## NEX-PUB-002-S06: Account closure

Use **Account settings > Close account**. NexBank will ask the customer to select a destination for any eligible remaining balance and confirm the request using the authorized method. Before closure, the bank checks for pending transactions, card holds, deposits, loans, disputes, unpaid charges, legal restrictions, and any required records. If something must be resolved, the customer will see the reason and next step. Do not close an account by chat or email. A high-value closure must follow the existing escalation design rather than a generic automated response.

## NEX-PUB-002-S07: Inactivity and dormancy

NexBank proposes to notify a customer before applying any inactivity or dormancy restriction and to explain the secure reactivation route. Because the project does not define a dormancy period, charge, or reactivation evidence, NexAssist must not quote one. A customer asking whether an account is dormant needs an authenticated account-status lookup or an authorized support review. Product, compliance, and operations must approve this section before publication.
