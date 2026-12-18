# Presales AI Skills for Claude

A set of reusable [Claude Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for **cloud and AI/ML presales solutions architects**. They cover the presales lifecycle, from discovery to decks, architecture, pricing and SOW writing, across AWS, Azure and Google Cloud and data/AI ISVs such as Databricks and Snowflake.

All skills are generic and vendor-neutral where possible. Company names, templates and file locations are placeholders you configure for your own organisation.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`skill-orchestrator`](skill-orchestrator/SKILL.md) | Routes a request to the right skill(s) and chains them in order (e.g. discovery → architecture → SOW) | "Design a RAG chatbot POC on Azure and write the SOW sections" |
| [`ai-discovery-copilot`](ai-discovery-copilot/SKILL.md) | Prepares, runs and follows up AI/ML discovery calls: decodes customer statements, picks the solution pattern, prioritised questions, readiness score, pre-SOW questionnaire | "Prep me for a GenAI discovery call with a logistics company" |
| [`ai-usecase-customer-deck`](ai-usecase-customer-deck/SKILL.md) | Builds a short (5–6 slide) customer-facing `.pptx` of relevant AI use cases from your case-study tracker, on your company template, with icons and infographics | "Make a deck of relevant AI use cases for a tyre manufacturer" |
| [`ai-workshop-deck`](ai-workshop-deck/SKILL.md) | Builds a full 13-slide AI workshop deck: agenda, account overview, value chain, use cases with POC/production status, proven impact, architecture, roadmap | "Create an AI workshop deck for a hospital chain" |
| [`drawio-architecture`](drawio-architecture/SKILL.md) | Generates clean `.drawio` solution architectures (input → cloud/ISV processing groups → output, serverless vs server-based compute, security band) plus a Solution Overview; single or multi-phase | "Draw an agentic AI architecture on AWS Bedrock in 2 phases" |
| [`sow-solution-sections`](sow-solution-sections/SKILL.md) | Writes SOW sections (Solution Overview, Implementation, Testing, Prerequisites, Risks & Assumptions, WBS effort table) for POC or production, optionally as `.docx` | "Write the SOW sections and effort table for this POC" |
| [`aws-architecture-pricing`](aws-architecture-pricing/SKILL.md) | Prices an AWS architecture using the AWS Pricing MCP server, with stated assumptions, a monthly cost table and a Pricing Calculator checklist | "What will this architecture cost per month on AWS?" |
| [`agentic-ai-security-best-practices`](agentic-ai-security-best-practices/SKILL.md) | Applies agent security and governance practices (separate agents, per-agent identity, user identity federation, registry, gateway) with a GCP / Azure / AWS service mapping | "Review the security of this multi-agent design" |

## How the skills fit together

```
discovery call ──► ai-discovery-copilot
       │
       ▼
customer pitch ──► ai-usecase-customer-deck  /  ai-workshop-deck
       │
       ▼
solution design ─► drawio-architecture  (+ agentic-ai-security-best-practices for agents)
       │
       ▼
commercials ─────► aws-architecture-pricing
       │
       ▼
proposal ────────► sow-solution-sections
```

`skill-orchestrator` sits on top and picks the chain for you. It also references general-purpose skills (e.g. `pptx`, `docx`, `xlsx`, `rag-architect`, `solution-architect`) and uses them if they are installed. They are not part of this repo.

## Installation

**Claude.ai / Claude desktop:** zip a skill folder (with `SKILL.md` at its top level) and upload it under *Settings → Capabilities → Skills*.

**Claude Code:** copy the folders into `~/.claude/skills/` (personal) or `.claude/skills/` in a project:

```bash
git clone https://github.com/satyambasil18/presales-ai-skills.git
cp -r presales-ai-skills/*/ ~/.claude/skills/
```

## Configure for your organisation

Before first use, fill in the placeholders:

- **Company template & branding** (`ai-usecase-customer-deck`, `ai-workshop-deck`): path to your `.pptx` template, logo, brand accent colour, footer text and contact details.
- **Case-study tracker** (`ai-usecase-customer-deck`, `ai-workshop-deck`, `ai-discovery-copilot`): an `.xlsx` or Google Sheet with one row per delivered project (Project, Use Case, Services, OEM, Type, Problem, Solution, Impact).
- **Partner name** (`sow-solution-sections`): replace `<Partner>` with your company name, and optionally point to your SOW `.docx` template.
- **AWS Pricing MCP** (`aws-architecture-pricing`): connect `awslabs.aws-pricing-mcp-server` with valid AWS credentials.

## Requirements

- Python 3 with `python-pptx`, `python-docx`, `openpyxl` (decks, SOW docx, tracker reading)
- Node.js with `react-icons` and `sharp` (icon and infographic rendering for decks)
- LibreOffice and `pdftoppm` (rendering slides for visual QA)

## Disclaimer

These skills help draft presales material. Always verify cloud service names, prices, funding-programme terms and customer facts before sharing anything externally. Never put customer names or data in a deck or SOW without permission.

## License

MIT. See [LICENSE](LICENSE).
