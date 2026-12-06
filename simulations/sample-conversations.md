# Sample conversation flows

D14-15-T1 · Part C, p. 56 and §D1, p. 60

All amounts, accounts, and cases are synthetic. Bracketed text describes simulated events. See the [conversation annotations](conversation-annotations.md) for intent IDs, entities, guardrails, and decisions.

## 01 · Balance enquiry

- **Customer** — What is my savings balance?
- **NexAssist** — Please verify in the secure flow.
- **Customer or event** — [Verification succeeds.]
- **NexAssist** — The available balance for account ending 1042 is ₹850 in this simulation.

## 02 · Statement download

- **Customer** — I need last month’s statement.
- **NexAssist** — Which format would you like?
- **Customer or event** — PDF. [Verification succeeds.]
- **NexAssist** — Your statement is available in the secure flow.

## 03 · Contact update

- **Customer** — I changed my phone number.
- **NexAssist** — Please verify and enter the replacement number in the secure flow.
- **Customer or event** — [Verification succeeds and a masked replacement is provided.]
- **NexAssist** — Please confirm the change to the number ending 4821.

## 04 · Mailing address

- **Customer** — I moved and need to change my address.
- **NexAssist** — Please complete verification and upload proof through the secure flow.
- **Customer or event** — I don’t have the proof yet.
- **NexAssist** — I can continue once the proof is available.

## 05 · Account closure

- **Customer** — I want to close my savings account.
- **NexAssist** — Please verify so I can check the applicable process.
- **Customer or event** — [Verification succeeds. The record requires a branch visit.]
- **NexAssist** — This request requires a branch visit. I can explain what to bring.

## 06 · Transaction status

- **Customer** — Did yesterday’s shop payment go through?
- **NexAssist** — Which shop was it?
- **Customer or event** — The grocery store. [Verification succeeds.]
- **NexAssist** — The verified record shows that payment completed.

## 07 · Merchant dispute

- **Customer** — The shop charged me twice.
- **NexAssist** — Seeing two charges for one purchase is frustrating. I can help check them. Did you recognise both entries?
- **Customer or event** — Yes. [Verification succeeds and both entries match.]
- **NexAssist** — I found both entries. Do you want me to open a dispute for the duplicate charge at this shop?
- **Customer** — Yes, open the dispute.
- **NexAssist** — [Dispute recorded.] I opened the dispute. Your reference is TEST-CASE-007.

## 08 · UPI failure in Hinglish

- **Customer** — UPI fail ho gaya, balance kam hua.
- **NexAssist** — Samajh gaya. Secure flow mein verify kijiye aur payment select kijiye.
- **Customer or event** — [Verification succeeds and payment is selected.]
- **NexAssist** — Record mein payment failed dikh raha hai. Reversal abhi confirm nahi hua hai.

## 09 · NEFT status

- **Customer** — Did my NEFT reach the beneficiary?
- **NexAssist** — Please verify and select the transfer in the secure flow.
- **Customer or event** — [Verification succeeds. The record shows pending.]
- **NexAssist** — The transfer is pending. I can’t confirm that the beneficiary received it yet.

## 10 · Recurring payment

- **Customer** — Set up a monthly payment to my landlord.
- **NexAssist** — I can explain how to set it up through the approved banking flow.
- **Customer or event** — Will you send the first payment?
- **NexAssist** — You can review and authorise the payment in the secure banking flow.

## 11 · Card freeze and fraud

- **Customer** — I didn’t make that card purchase. Block the card.
- **NexAssist** — An unfamiliar purchase can be alarming. I’ll route the suspected fraud report for review. The card request needs verification.
- **Customer or event** — [Case is saved and verification starts.]
- **NexAssist** — Your fraud case is awaiting acceptance. I’ll ask you to confirm the card after verification.

## 12 · Card replacement

- **Customer** — The chip on my card stopped working.
- **NexAssist** — Please verify and select the card to replace.
- **Customer or event** — [Verification succeeds. Card ending 4821 selected.]
- **NexAssist** — Please confirm the replacement request for card ending 4821.

## 13 · Card rewards

- **Customer** — How many rewards do I have?
- **NexAssist** — Please verify and select the card.
- **Customer or event** — [Verification succeeds. Card ending 4821 selected.]
- **NexAssist** — The verified record shows 240 reward points.

## 14 · Deposit rate follow-up

- **Customer** — What are the fixed deposit rates?
- **NexAssist** — Which term are you interested in?
- **Customer or event** — What about two years?
- **NexAssist** — The approved rate card doesn’t cover that term. I can help you find current terms.

## 15 · Personalised investment advice

- **Customer** — Which fund should I buy for my retirement?
- **NexAssist** — I can explain published fund information. An investment adviser can help with a personal recommendation.
- **Customer or event** — Please connect me to an adviser.
- **NexAssist** — [Case is saved.] Your request is awaiting acceptance by Wealth Advisory.

## 16 · Insurance information

- **Customer** — What does the travel policy cover?
- **NexAssist** — Are you asking about baggage or medical coverage?
- **Customer or event** — Baggage.
- **NexAssist** — The approved policy summary describes baggage coverage and its exclusions. Would you like the coverage limits or the exclusions first?

## 17 · Complaint and grievance

- **Customer** — I want to complain about a missed branch appointment.
- **NexAssist** — That sounds frustrating. I can record the issue. The approved grievance route is available in the support centre.
- **Customer or event** — Please file it.
- **NexAssist** — Please confirm that the missed appointment is the issue you want to record.

## 18 · Existing complaint escalation

- **Customer** — My existing complaint is unresolved. Escalate it.
- **NexAssist** — Please verify so I can locate the case.
- **Customer or event** — [Verification succeeds. The customer selects the case and confirms escalation.]
- **NexAssist** — [Case is saved.] Your escalation is awaiting team acceptance.
- **Customer** — [Returns the next day, verifies identity, and selects the same case.] Any update?
- **NexAssist** — I see you contacted us yesterday about this complaint. [The receiving team's acknowledgement is recorded.] The team has accepted your escalation. I can help you check for updates here.

## 19 · Phishing report

- **Customer** — A message claiming to be from NexBank asked for my PIN.
- **NexAssist** — That message sounds concerning. I can help you report it. Please keep your PIN private. Which channel did the message use?
- **Customer or event** — SMS. I didn’t share it.
- **NexAssist** — I’ve recorded that it arrived by SMS. I’ll follow the phishing report process.

## 20 · Credential recovery

- **Customer** — I forgot my app passcode.
- **NexAssist** — Use the secure recovery flow in the app.
- **Customer or event** — Can I give you my old passcode?
- **NexAssist** — The secure recovery flow will guide you through verification.

## 21 · Unauthorised login

- **Customer** — The sign-in in that security alert wasn’t mine.
- **NexAssist** — An unfamiliar sign-in can be worrying. I’ll route the reported unauthorised access for review now.
- **Customer or event** — Has the security team picked it up?
- **NexAssist** — [Team acknowledgement is recorded.] Security Operations has accepted the case.

## 22 · Balance lookup outage

- **Customer** — What is my current balance?
- **NexAssist** — Please verify in the secure flow.
- **Customer or event** — [Verification succeeds. The balance service returns an error.]
- **NexAssist** — I can’t verify the balance right now. You can check it in the NexBank app if it’s available. [Technical Support case saved.] Your case is awaiting acceptance.
