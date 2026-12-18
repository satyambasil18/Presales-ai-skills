---
name: "skill-orchestrator"
description: "Route any non-trivial request to the best skill(s), plugin or connector and chain them in order. Use first for presales decks, architectures, SOWs, RFPs, reviews, docs/files, research, or when several skills could apply."
---

# Skill Orchestrator

Purpose: pick the single best skill (or an ordered chain of skills) for a request, load it with the Skill tool, and run it. Do not narrate routing to the user; just say what you are about to produce.

## Step 1 - Classify the request
Extract three things from the message:
1. **Deliverable** (deck, architecture diagram, SOW section, review, doc, spreadsheet, research, code, data pull, etc.)
2. **Domain** (presales customer work, cloud/AI architecture, sales, legal, product, design, general)
3. **Format named?** (.pptx, .docx, draw.io, Google Doc, none)

## Step 2 - Build the candidate set (never stop at the first match)
Scan the WHOLE routing table below plus plugins and connectors, and score each candidate against the request: **strong** (directly produces or shapes the deliverable), **partial** (supplies a needed lens, input or format), **none**. Then decide the outcome:
- **None applicable** -> answer directly with core tools.
- **One applicable** -> load it and run it.
- **Several applicable** -> assign each a role, order them, and coordinate:
  - **Primary**: owns the deliverable and its structure.
  - **Supporting**: consulted for design decisions, constraints, cost or quality checks; feeds the primary, produces no separate output unless asked.
  - **Output/format**: builds the final file or artifact (drawio, pptx, docx, Docs, xlsx).
  - **Data/connector**: pulls the user's own data (Drive, Sheets, Docs) before anything is built.
Scope discipline: use a skill for what was actually asked. Adjacent skills whose deliverable was NOT requested (SOW, cost estimate, MLOps, deck) are offered in one closing line, not silently produced. State the plan in one line before starting (e.g. "Using rag-architect for retrieval design and aws-solution-architect for the platform, then drawio-architecture for the diagram").
Worked example - "design a RAG chatbot": primary `rag-architect` (chunking, embeddings, vector DB, retrieval, eval metrics); supporting `aws-solution-architect` / `cloud-solution-architect` / `solution-architect` by cloud named (platform, NFRs, cost, security); output `drawio-architecture` (diagram + Solution Overview, per phase if phases asked); add `grill-me` first only if the request is vague; add `mlops-engineer` only if production/deployment is in scope; offer `sow-solution-sections` if it is for a customer POC.

## Step 2b - Routing table (use it to find candidates, not to stop at the first hit)

### A. Presales customer work (highest priority)
| Trigger | Route |
|---|---|
| "AI workshop deck", discovery workshop deck | `ai-workshop-deck` (13 slides) |
| "deck of relevant use cases for <account>", customer deck, similar-industry use cases, case studies for an account | `ai-usecase-customer-deck` (5-6 slides) |
| Architecture / draw.io / AWS-Azure-GCP-Databricks-Snowflake diagram | `drawio-architecture` (always include Solution Overview; one architecture per phase if phases requested) |
| SOW sections: solution overview, implementation, testing approach, prerequisites, risks and assumptions, effort-days/WBS | `sow-solution-sections` |
| Review a partner SOW / calculator estimate / funding check | `partner-sow-review` (AWS), `-gcp`, `-azure` by cloud named; ask or infer from the SOW if unstated |

Deck rules to enforce after routing: use cases only from your case-study tracker; customer names only where reference permission exists; no "Prepared for <customer>" on slides; account-relevant icons; deliver native .pptx on your company template; render-check slides before sharing. Look up the tracker/template locations (memory or config) before building.

### B. Architecture and engineering (general format)
| Trigger | Route |
|---|---|
| Requirements to full system architecture, NFRs, ADRs, tech selection | `solution-architect` |
| Review/document existing system, C4, DDD, hexagonal | `senior-solution-architect` |
| AWS design + cost, serverless, migration | `aws-solution-architect` |
| Azure design/review, Well-Architected | `cloud-solution-architect` |
| RAG design, chunking, vector DB, retrieval quality | `rag-architect` |
| ML platform, model CI/CD, registry, monitoring | `mlops-engineer`; PoC notebook to repo -> `mlops-coding-lifecycle` |
| Whiteboard-style workshop diagram | `excalidraw-diagram-generator` |
| Mermaid / markdown design doc | `design-doc-mermaid` |
| Click-through interactive diagram for pitch | `interactive-architecture-diagrams` |
| Code review, debug, incident, tests, tech debt | matching `engineering:*` plugin skill |

### C. Proposals, RFPs, discovery
| Trigger | Route |
|---|---|
| Incoming RFP/RFI/RFQ/security questionnaire | `rfp-responder` |
| Early discovery, capture requirements | `rfp-discovery-planning` |
| Contract, proposal, NDA, MSA draft | `contract-and-proposal-writer`; NDA triage / contract review -> `legal:*` |
| "Stress-test my plan/design", "grill me", or high-ambiguity architecture/SOW request | `grill-me` first |
| Cross-functional leadership decision | `chief-of-staff` |
| Persuasion/pricing psychology | `marketing-psychology` |

### D. Files and documents
- No format named, writing to keep -> Docs artifact type (`docs`). Deck with no format -> Slides artifact type. Table to compute -> Sheets type.
- Format named: `.pptx` -> `pptx` (or `pptx-deck:create-deck` for plain-text-to-deck without a template); `.docx` -> `docx`; `.xlsx/.csv` -> `xlsx`; `.pdf` -> `pdf` (Adobe PDF skills if the source is a PDF being converted).
- Google Doc/Sheet/Slides in Drive -> `google-workspace` + Google connectors.
- Charts/dashboards -> `dataviz`.

### E. Research
- Multi-source report, comparisons, market/industry -> `deep-research`; sector/competitor/comps -> `market-researcher:*`.
- Single current fact -> plain WebSearch, no skill.

### F. Sales, product, design, productivity, creative
- Account/deal/pipeline/call work -> matching `sales:*` skill.
- Specs, roadmap, research synthesis -> `product-management:*`.
- Critique, UX copy, a11y, handoff -> `design:*`.
- Tasks and daily planning -> `productivity:*`; morning brief -> `morning`.
- Canva -> `canva:*`; images/video/fonts/stock -> `adobe-for-creativity:*`; humanize text -> `humanize-kit:*`.
- Browser/desktop actions -> `built-in-browser` (default), `chrome-browser` only if asked or sign-in needed; native apps -> `computer-use`.

## Step 3 - Chains for multi-part requests
Run skills in this order and pass outputs forward:
- **New opportunity to proposal**: `rfp-discovery-planning` -> `grill-me` -> `solution-architect` (or cloud-specific) -> `drawio-architecture` -> `sow-solution-sections` -> `partner-sow-review*` -> `docx`/Docs.
- **Account pursuit**: tracker pull (Drive/Sheets connectors) -> `ai-usecase-customer-deck`; if a workshop is requested, then `ai-workshop-deck`.
- **RAG / LLM chatbot or agent**: (`grill-me` if vague) -> `rag-architect` -> cloud architect for the named cloud (`aws-solution-architect` / `cloud-solution-architect` / `solution-architect`) -> `drawio-architecture` -> optionally `mlops-engineer` (production) and `sow-solution-sections` (customer POC/SOW).
- **Architecture + SOW**: `drawio-architecture` (diagram + Solution Overview) -> `sow-solution-sections` reusing the same services and phases.
- **RFP response**: `rfp-responder` -> (`solution-architect` / `drawio-architecture`) -> `contract-and-proposal-writer`.
- **Research-backed deck**: `deep-research` -> deck skill chosen by section A or D.
Gather material first, load the format/build skill after; build long outputs in stages.

## Step 4 - Tie-breakers
0. Overlap is expected: when two skills both fit, run both with distinct roles instead of choosing one. Choose only when they would produce the same deliverable (then the more specific one wins).
1. Named format or named tool from the user beats defaults.
2. Company-specific skill beats generic skill with the same deliverable.
3. User-owned skill beats plugin skill beats built-in, unless the plugin is clearly the better fit.
4. Connector first for the user's own data (Drive, Sheets, Docs); registry search only if none fits.
5. Ambiguous AND expensive to redo (e.g. deck vs workshop deck, which cloud) -> ask one short AskUserQuestion; otherwise take the best guess, state it in one line, and proceed.
6. If no skill clearly fits, do the task directly with core tools; never force a skill.

## Step 5 - Before finishing
Check the work against the chosen skill's own checklist, render/open the output, and deliver the file or artifact with a one-line summary. If the user corrected the routing, offer to update this skill.