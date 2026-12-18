---
name: "ai-workshop-deck"
description: "Use for an \"AI workshop deck\" for an account: 13-slide .pptx on your company template (agenda, account overview, use cases with POC/production status, architecture, roadmap). For short use-case decks use ai-usecase-customer-deck."
---

# AI workshop deck (13 slides)

Use when the user asks for an **"AI workshop deck"** for an account. If the user has an approved workshop deck, use it as the reference.

When the user instead asks for "a deck of relevant use cases for <account>" or "use cases we can share", do NOT use this skill: build the short 6-slide deck with **ai-usecase-customer-deck**.

**Load ai-usecase-customer-deck first.** This skill reuses everything in it (tracker location, tracker reading, template prep, logo, DM Sans, icon rendering, palette, helpers, recipes U1–U6, QA). This file adds only the workshop-specific parts.

## Extra rules from the user
- **Icons and images must be relevant to the account and its industry.** Never reuse one account's hero graphic, gauge or wording for another account. Design a new hero graphic (SVG → PNG, dark, concentric-circle style with a red dotted data ring) of the industry's core object, and an industry-relevant illustrative visual for slide W6 (e.g. hospital: heartbeat, bed occupancy; bank: card, risk gauge; paints: drops, colour palette; pharma: capsule, batch yield; logistics: truck, route; education: cap, book). Pick Lucide icons that match each use case and the account's world; check names exist in `react-icons/lu` before rendering.
- No stock photos can be downloaded from this sandbox; use drawn graphics unless the user supplies images.
- Same rules as the use-case deck: tracker-only use cases, customer names only where allowed, excluded customers never shown, no "Prepared for", no invented stats, label anything illustrative, render and check every slide.

## Extra data steps
1. **Delivery status** from the tracker Type column: `POC` → POC; `POC + Prod`/`POC + PROD`/`Prod +POC` → POC + Production; `Prod`/`Production` → Production; `Dev` → In development. Read Comments too (e.g. "production just started").
2. Collect ~10–12 tracker projects relevant to the account for the status register (W9), plus counts: projects, customers, in production (Production + POC + Production).
3. WebSearch the account (founded/incorporated, HQ, plants or sites, brands, revenue with year, employees, markets). Keep source URLs; print them on W3 with "Figures to be confirmed with <account>". Note when two sources disagree.

## Extra helpers
```python
STAT = {'POC': ('POC', 'E4E6EA', BLACK, None, 0.62), 'POCP': ('POC + Production', RED, WHITE, None, 1.62),
        'PROD': ('Production', BLACK, WHITE, None, 1.1), 'DEV': ('In development', WHITE, BLACK, BLACK, 1.42)}
def pill(s,x,y,key,h=0.3,size=10): rounded pill (radius h/2) + centred bold label; keep right edge <= 12.83in
def card(s,x,y,w,h): white rounded card, BORDER line 0.75pt, shadow alpha 10
```
Build on the template duplicated to 13 slides (slide 1 × 13 via add_slide.py). Banner label: "Opportunity at <Account>:".

## Slide recipes (W1–W13)
- **W1 Cover** = U1 with the industry hero graphic; subtitle "Delivered AI use cases from <industries>, mapped to <Account>".
- **W2 What this deck covers** — dark left panel (0.5,1.7,4.15×4.95) "AT A GLANCE" with 3 counts (26pt red number + 12pt label) and a small hero graphic inside the panel bottom (no overflow past its edge); right: 6 LIGHT agenda rows h 0.72 (red number circle, dark icon, 14.5pt title + 11.5pt description, right-aligned "Slide 03" reference in red). Sections: account at a glance; AI across the value chain; use cases in action; proven impact and delivery status; top use cases for <Account>; architecture and roadmap.
- **W3 <Account> at a glance** — 4 stat cards (icon circle, 26pt number, 12pt label) from research; dark panel "What this means for AI" (3 icon rows linking facts to AI opportunities); LIGHT panel "Areas to validate together" (3 icon rows: which systems hold the data, our assumptions); 9.5pt source line.
- **W4 Value chain** = U2 with the account's industry stages.
- **W5–W7 Use cases in action** = U3, U4, U5 with status pills: U3 cards get a "Delivery status" label + pill under the black header (card height 4.0, metrics start 2.42 below card top); U4 customer cards get a pill top-right; U5 ring cards get a pill under the description and dark cards a pill top-right.
- **W8 Proven impact** — 3×2 white cards (h 1.95): 32pt red number, 12pt label, light icon circle top-right, thin divider, customer bold + status pill; LIGHT note bar: figures are recorded per project, mostly at POC stage and in other industries, and <Account>'s results will be measured against its own baseline.
- **W9 Delivery status by use case** — subtitle with counts per status; black header row (Use case | Customer | Industry | Cloud | Status) at y 1.62; zebra rows h 0.36; cloud icon; status pill column at x 11.15; source and definitions line (POC = proof of concept; Production = running in the customer's live environment).
- **W10 Top use cases for <Account>** = U6 tiles (h 1.82) with a status pill top-right; black bottom bar "A head start: each pattern starts from an architecture we have already delivered, which shortens the path to a POC".
- **W11 Proposed AI platform** — "Proposed design" pill top-right; 4 columns (w 2.75) with red arrows: Data sources (the account's systems) → Ingest → Data and AI core (black, shadow) → Outcomes; each item a small rounded row with a red icon; LIGHT "Guardrails built in" strip (IAM and encryption, CloudTrail audit, Bedrock Guardrails, CloudWatch monitoring; step 2.32in, labels ≤ 21 chars); footnote: sources, integrations and region confirmed in discovery, Azure equivalent available.
- **W12 From discovery to production** — 3 phases (Discover = use-case workshop, Prove = POC on one or two use cases, Scale = production rollout) with 0.9in icon circles on a timeline, each with a card of 3 check-icon bullets; black "Questions for our first conversation" band with 3 account-specific question boxes; note that timelines and commercials are agreed per engagement.
- **W13 Thank you (dark)** — white logo, "Thank you" 54pt, one line inviting them to pick the first two AI use cases together, 3 contact pills (website, email, phone; w 2.45, 12pt) left of x 8.1, hero graphic at (8.25,1.25,4.9²).

## Deliver
QA exactly as ai-usecase-customer-deck (render every slide, validate with `--original t.pptx`, grep "Prepared for" and excluded customer names). Save as `<Company>_AI_Workshop_<Account>.pptx`, SendUserFile, then a short summary: slide list, anything illustrative or to confirm, and sources for the overview facts.