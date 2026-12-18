---
name: "sow-solution-sections"
description: "Write SOW sections (Solution Overview, Architecture Considerations, Implementation Details, Production Deployment, services, out of scope, Testing Approach, WBS effort table, Prerequisites, Risks & Assumptions) for POC or production in the user's SOW tone and Word template style; pairs with drawio-architecture."
---

# SOW solution sections – partner SOW style

Use when the user asks for SOW content: solution overview, implementation overview/details, testing approach,
risks/assumptions/prerequisites, effort days / WBS table, for a POC or production engagement. The design
comes from the **drawio-architecture** skill (build the diagram first if none exists, and reuse its group
numbering and phases). Style and content rules below are distilled from a set of real cloud-partner AI/ML SOWs (manufacturing,
BFSI and insurance, POC and production).

## Deliverable
- A `.docx` with the requested sections, built with `sow_docx.py` (Appendix B) so headings, numbered lists,
  bold-topic points and the effort tables match the template: WBS table title row navy `#16365C` with white
  bold text, section rows light blue `#8DB4E2`, column-header rows peach `#FFCC99`, Calibri 10pt, grey grid,
  bold Total rows; summary table "Implementation Effort & Charges".
- **Template**: if the user attached or linked a previous SOW .docx (or one is findable in their Drive or
  connected folder), pass it as `template` so its styles, header ("SOW Document") and footer
  ("Company Confidential", company logo, page numbers) are reused; body content is replaced.
- Insert the architecture as a picture only if a real PNG export exists (not the engine's preview sketch);
  otherwise leave the "<Cloud> Architecture Diagram" heading with the standard caption and say so.
- In the reply: one line on what the document contains and the total person-days; no recap.

## Section order and exact wording
1. `# Proposed Solution & Architecture` – "To address the objectives defined in the problem statement,
   <Partner> proposes the <Azure|AWS|GCP> Cloud Deployment Architecture below. Best practices and business
   continuity principles will be applied, and the following considerations /Architecture Approach are being taken."
   - `## <Cloud> Architecture Diagram` + caption "Architecture is for representational purposes only and not
     all the connectivity/services are shown."
   - `## Solution Overview` – "The architecture workflow contains the following steps:" then numbered steps,
     restarting at 1 under each bold phase header ("Phase 1 – Multimodal Ingestion & RAG Foundation").
     Use sub-bullets only for short enumerations under a step. End a phase with "Phase 1 concludes with …".
   - `## Architecture Considerations` – "Solution will be hosted in any <Cloud> region closest to customer."
     (name it when known, e.g. asia-south1 – Mumbai / Central India) and "Solution can be deployed directly
     into any of the following environments based on the requirements." + Development / UAT / Production.
2. `# Implementation & Testing Procedure`
   - `## Implementation Details` – per phase, numbered, each starting with an imperative verb: Configure,
     Develop, Implement, Integrate, Provision, Deploy, Enable, Build, Store. Name the component in brackets
     the way the SOWs do ("Develop a Python-based Azure Function (Ingestion Router) to …"). Final line per phase:
     "Phase N concludes with a fully functional … delivering …".
   - `### Production Deployment` (production scope only) – the standard 13 points: replicate the solution for
     production; ensure it works as in testing; enable network security; enable privacy; implement access
     control; requirement gathering based on the Go Live checklist; implement per the checklist; unit test
     and validate; test with mock data; document the SOP; SOP guides operations; hand over to the customer
     for validation; customer checks against success criteria before go-live.
   - `### <Cloud> Services Recommendations & inclusions` – bullet list of every service on the diagram
     (alternative heading "Support Services" is also acceptable for GCP).
   - `### Out of scope` – always: "Any Product(s) not listed in this document are out of scope.",
     "On-premises infrastructure setup or integration."; add what applies: front-end/UI development,
     LLM fine-tuning / custom model training, continuous MLOps retraining, multilingual content, etc.
   - `## Testing Approach` – "The following are the high-level overview of the testing approach, full
     testcases will be provided during the implementation:" then numbered points, each a concrete check:
     "Upload … Verify …", "Validate … Confirm …", "Submit … Confirm …", "Test …". Cover ingestion per input
     type, delete/update handling, auth & negative tests (missing/expired/tampered token, blocked direct
     access), access trimming (RLS/BU filter), each tool/agent, model selection/defaults, response structure
     and citations, guardrails/PII, fallbacks & errors, multilingual, performance/latency, observability
     & alerts, UAT. POC SOWs may use 3–8 points; production/complex ones 15–26.
3. `# Scope of Project, Activities and Schedule` – "Below is the detailed Project Scope." then
   `## Project Plan and Work Break Down List for <Cloud>` (WBS table) and, under Pricing,
   `## <Partner> Setup / Implementation Charges` (summary table, totals auto-computed).
4. `## Risks, Assumptions and Dependencies` – **Prerequisites** then **Risks and Assumptions**, each point
   "Bold Topic: one or two sentences." For POC add: "This scope is limited to the Proof of Concept (POC)
   development phase, however, the pricing estimates for the Production environment are also included for reference."
   when production pricing is shown.

## Tone
- Formal, plain, declarative; present/future tense ("The Customer will provide …", "<Partner> will deliver
  the solution as a secure backend API service …"). "Customer" always capitalised; <Partner> named as provider.
- One idea per point; concrete numbers whenever known (limits, sizes, SLAs, response-time targets with the
  model they apply to, dataset sizes such as "20-30 query-and-answer pairs", "minimum of 3–4 test cases").
- Exact product and model names (latest official names, verify by web search); mark open items as
  "The Customer will confirm …". No marketing language, no internal notes.

## Prerequisites – cover what applies
Access & permissions to provision services (subscriptions/projects, quotas, model access in region) •
source data delivery (formats, language, quality, volume, folder/metadata hierarchy, historical backfill) •
authentication/IdP details (issuer, audience, signing keys, claims, SSO, Entra/Okta) and who owns sign-in •
frontend/UI ownership (the Partner delivers backend API unless agreed) and client-side duties (STT, rendering,
retries) • integration endpoints & credentials (SAP, SQL Server, CRM, SharePoint, Teams) and KT sessions •
business inputs to confirm and freeze (models list & default, languages, thresholds, character limits,
report/document templates, metric definitions, retention periods, nudge rules) • test baseline / golden
dataset and SME availability for validation & UAT • labelled datasets for ML (quality, quantity per class,
balance) • network/landing zone components owned by the Customer.

## Risks and Assumptions – cover what applies
Effort indicative and subject to change with approach, data readiness and integration complexity •
LLM non-determinism; AI accuracy probabilistic, human oversight for critical decisions, the Partner not
responsible for business outcomes • accuracy depends on data quality/consistency (scanned, handwritten,
password-protected, degraded inputs) • **OEM / service constraints**: rate limits and quotas (TPM/RPM, GSUs),
model and feature availability by region and roadmap, **preview features named explicitly** with the
Customer's acceptance, payload/timeout limits (e.g. APIM/API Gateway), licensing limits of SaaS components
(e.g. Power Apps ~6,000 requests/user/day, Power Automate flow limits) with "<Partner> shall propose suitable
alternative approaches" • costs estimated from Customer-provided volumes; deviations raise consumption •
latency drivers (multi-tool calls, video pre-processing, model choice) • scope boundaries (input formats,
languages, no fine-tuning, static training data, no continuous retraining) • security responsibility split
(token correctness, link expiry, data residency) • timeline depends on Customer dependencies; phase 2 starts
after phase 1 and may be refined from phase 1 learnings • third-party/ISV system availability (SAP, SQL,
SharePoint) managed by the Customer.

## WBS effort table – structure and calibration (person-days, 0.5 steps)
Columns: Roles | Responsibility | Sub task | Effort required (person days). Responsibility: P (Partner),
C (Customer), P/C (joint – needs Customer input). Blocks in this order:
1. **Deployment Architecture Assessment and Documentation** – Tech V - Architect: understand requirements /
   current architecture and create a blueprint (0.5–1); documentation of work – Architecture, Security,
   Governance policies, Technical Spec (0.5–1). Total 1–2.
2. **Development Environment and Infrastructure Setup** – Tech V - Architect: provision services, configure
   gateway/identity/secrets, gather sample data (P/C). Typical 3–4; 15–17 when landing zone, firewalls,
   load balancers, VPC-SC or SSO/bot registrations are in scope.
3. **Development** (one block per phase: "Development (Phase 1)", "Azure AI Application Development (Phase 2)")
   – Tech III - Sr. Consultant, one row per component from Implementation Details; most rows 0.5–1.5,
   complex pipelines/agents 2–3, ML training 3, evaluation/tuning against the test baseline 1.5–2,
   prompt engineering 1–2. Typical phase 20–60.
4. **Production Implementation** (production only, Tech III, total 10): replicate for production 2; network
   security, privacy & access control 0.5; Go Live checklist requirements 1; implement per checklist 2.5;
   unit testing & validation 1; validate with mock data 1; document the SOP 1; handover for validation (C) 1.
5. **Testing of applications** – unit, integration, security & privacy, UAT support & fixes; ≈15–35% of
   development (examples: 9 for 33, 18 for 48, 8 for 59).
6. **Project Management** – Technical Project Manager III, P, "Project will conduct governance with Technical
   Team and Customer Stakeholders": 3–8 (≈5–8% of total).
Reference totals seen in practice: ~60 (2 phases + production), ~76, ~85 (POC, 2 phases),
~93 (GCP, heavy network setup). Keep numbers defensible; never pad.

## Build (Appendix B)
```python
from sow_docx import build
spec = {"sections": [
  {"kind": "heading", "level": 1, "text": "Proposed Solution & Architecture"},
  {"kind": "para", "text": "To address the objectives ..."},
  {"kind": "heading", "level": 2, "text": "Solution Overview"},
  {"kind": "para", "text": "The architecture workflow contains the following steps:"},
  {"kind": "steps", "title": "Phase 1 – ...", "items": ["...", ["sub-point", "sub-point"], "..."]},
  {"kind": "bullets", "title": None, "items": ["Azure Functions", "..."]},
  {"kind": "topics", "title": "Prerequisites", "items": [["Customer Authentication", "The Customer's ..."]]},
  {"kind": "table_wbs", "title": "Project Plan and Work Break Down List",
   "blocks": [{"name": "Deployment Architecture Assessment and Documentation",
               "rows": [["Tech V - Architect", "P", "Understand ...", 0.5]]}]},
  {"kind": "table_summary"},
  {"kind": "image", "path": "arch.png", "width": 6.5, "caption": "Architecture is for representational ..."}]}
build(spec, "Customer_SOW_Sections.docx", template="previous_sow.docx")   # template optional
```
Check the result: convert with `soffice --headless --convert-to pdf`, rasterise a page or two with
`pdftoppm -r 60 -png`, look at the tables and lists, then send the .docx.

## Appendix B – sow_docx.py (write this file verbatim, then import it; needs python-docx)

```python
"""sow_docx.py - write SOW sections (Solution Overview ... Risks & Assumptions + effort tables) as a .docx in the partner SOW template look. If a template SOW .docx is given, its styles/header/footer are reused.  spec = { "customer": "Contoso Ltd", "cloud": "Azure", "diagram_png": "arch.png" | None,"""
import json, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches
NAVY, BLUE, PEACH = ('16365C', '8DB4E2', 'FFCC99')

def _shade(cell, hexfill):
 tcPr = cell._tc.get_or_add_tcPr()
 sh = OxmlElement('w:shd')
 sh.set(qn('w:val'), 'clear')
 sh.set(qn('w:color'), 'auto')
 sh.set(qn('w:fill'), hexfill)
 tcPr.append(sh)

def _cell(cell, text, bold=False, white=False, align=None, size=10):
 cell.text = ''
 p = cell.paragraphs[0]
 r = p.add_run(str(text))
 r.font.name = 'Calibri'
 r.font.size = Pt(size)
 r.bold = bold
 r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
 if white:
  r.font.color.rgb = RGBColor(255, 255, 255)
 if align == 'c':
  p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def _borders(tbl):
 tblPr = tbl._tbl.tblPr
 b = OxmlElement('w:tblBorders')
 for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
  el = OxmlElement(f'w:{e}')
  el.set(qn('w:val'), 'single')
  el.set(qn('w:sz'), '4')
  el.set(qn('w:color'), '808080')
  b.append(el)
 tblPr.append(b)

def _fmt(v):
 return str(int(v)) if float(v).is_integer() else str(v)

def _style(doc, name, fallback='Normal'):
 try:
  doc.styles[name]
  return name
 except KeyError:
  return fallback

def new_doc(template=None):
 if template:
  doc = Document(template)
  body = doc.element.body
  for el in list(body):
   if el.tag != qn('w:sectPr'):
    body.remove(el)
  return doc
 doc = Document()
 st = doc.styles
 st['Normal'].font.name = 'Calibri'
 st['Normal'].font.size = Pt(11)
 for lvl, size, col in ((1, 14, RGBColor(54, 95, 145)), (2, 14, None), (3, 13, None)):
  h = st[f'Heading {lvl}']
  h.font.size = Pt(size)
  h.font.bold = True
  h.font.name = 'Arial' if lvl > 1 else 'Calibri'
  h.font.color.rgb = col or RGBColor(0, 0, 0)
 return doc

def para(doc, text, bold_prefix=None, style='Normal'):
 p = doc.add_paragraph(style=_style(doc, style))
 if bold_prefix:
  p.add_run(bold_prefix).bold = True
 p.add_run(text)
 return p

def _bullet(doc, text, level=1, bold_prefix=None):
 """Bullet paragraph; uses 'List Bullet'/'List Bullet 2' when the template has them, else a '•' prefix."""
 name = 'List Bullet' if level == 1 else 'List Bullet 2'
 st = _style(doc, name, None)
 p = doc.add_paragraph(style=st or _style(doc, 'List Paragraph'))
 if not st:
  p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
  p.paragraph_format.first_line_indent = Inches(-0.2)
  p.add_run('•  ' if level == 1 else '–  ')
 if bold_prefix:
  p.add_run(bold_prefix).bold = True
 p.add_run(str(text))
 return p

def steps_fresh(doc, title, items):
 """Numbered list that always starts at 1 (own w:num instance)."""
 if title:
  para(doc, '', bold_prefix=title)
 numbering = doc.part.numbering_part.numbering_definitions._numbering
 style_name = _style(doc, 'List Number', 'List Paragraph')
 base_num = None
 if style_name == 'List Number':
  pPr = doc.styles['List Number'].element.pPr
  if pPr is not None and pPr.numPr is not None:
   base_num = pPr.numPr.numId.val
 new_id = None
 if base_num is not None:
  abstract = numbering.num_having_numId(base_num).abstractNumId.val
  num = numbering.add_num(abstract)
  num.add_lvlOverride(ilvl=0).add_startOverride(1)
  new_id = num.numId
 n = 0
 for it in items:
  if isinstance(it, (list, tuple)):
   for sub in it:
    _bullet(doc, sub, level=2)
   continue
  n += 1
  if new_id is None:
   doc.add_paragraph(f'{n}. {it}', style=_style(doc, 'List Paragraph'))
   continue
  p = doc.add_paragraph(str(it), style=style_name)
  numPr = p._p.get_or_add_pPr().get_or_add_numPr()
  numPr.get_or_add_ilvl().val = 0
  numPr.get_or_add_numId().val = new_id

def topics(doc, title, items):
 """'Topic: sentence' points - topic in bold (Prerequisites / Risks and Assumptions)."""
 if title:
  para(doc, '', bold_prefix=title)
 for topic, text in items:
  _bullet(doc, text, bold_prefix=f'{topic}: ')

def bullets(doc, items):
 for it in items:
  _bullet(doc, it)

def table_wbs(doc, title, blocks):
 rows = 2 + sum((len(b['rows']) + 3 for b in blocks))
 t = doc.add_table(rows=rows, cols=4)
 t.alignment = WD_TABLE_ALIGNMENT.CENTER
 _borders(t)
 widths = (Inches(1.4), Inches(1.0), Inches(3.4), Inches(1.1))
 i = 0

 def full(text, fill, white=False):
  nonlocal i
  c = t.cell(i, 0).merge(t.cell(i, 3))
  _cell(c, text, bold=True, white=white, align='c' if white else None)
  _shade(c, fill)
  i += 1
 full(title, NAVY, white=True)
 full('Implementation Breakup', BLUE)
 totals = []
 for b in blocks:
  full(b['name'], BLUE)
  for j, h in enumerate(('Roles', 'Responsibility', 'Sub task', 'Effort required (person days)')):
   _cell(t.cell(i, j), h, bold=True)
   _shade(t.cell(i, j), PEACH)
  i += 1
  tot = 0
  for role, resp, task, eff in b['rows']:
   for j, v in enumerate((role, resp, task, _fmt(eff))):
    _cell(t.cell(i, j), v, align='c' if j in (1, 3) else None)
   tot += float(eff)
   i += 1
  _cell(t.cell(i, 2), 'Total', bold=True)
  _cell(t.cell(i, 3), _fmt(tot), bold=True, align='c')
  i += 1
  totals.append((b['name'], tot))
 t.autofit = False
 for j, w in enumerate(widths):
  t.columns[j].width = w
 for r in t.rows:
  for j, w in enumerate(widths):
   r.cells[j].width = w
 doc.add_paragraph()
 return totals

def table_summary(doc, totals, title='Implementation Effort & Charges'):
 t = doc.add_table(rows=len(totals) + 3, cols=2)
 t.alignment = WD_TABLE_ALIGNMENT.CENTER
 _borders(t)
 c = t.cell(0, 0).merge(t.cell(0, 1))
 _cell(c, title, bold=True, align='c')
 _shade(c, BLUE)
 for j, h in enumerate(('Milestone Name', 'Effort required (person days)')):
  _cell(t.cell(1, j), h, bold=True)
  _shade(t.cell(1, j), PEACH)
 for k, (name, tot) in enumerate(totals, start=2):
  _cell(t.cell(k, 0), name)
  _cell(t.cell(k, 1), _fmt(tot), align='c')
 _cell(t.cell(len(totals) + 2, 0), 'Grand Total', bold=True)
 _cell(t.cell(len(totals) + 2, 1), _fmt(sum((x for _, x in totals))), bold=True, align='c')
 doc.add_paragraph()

def build(spec, out, template=None):
 doc = new_doc(template)
 totals = []
 for s in spec['sections']:
  k = s['kind']
  if k == 'heading':
   doc.add_heading(s['text'], level=s.get('level', 1))
  elif k == 'para':
   para(doc, s['text'], bold_prefix=s.get('bold'))
  elif k == 'image':
   doc.add_picture(s['path'], width=Inches(s.get('width', 6.5)))
   if s.get('caption'):
    para(doc, s['caption'])
  elif k == 'steps':
   steps_fresh(doc, s.get('title'), s['items'])
  elif k == 'bullets':
   if s.get('title'):
    para(doc, '', bold_prefix=s['title'])
   bullets(doc, s['items'])
  elif k == 'topics':
   topics(doc, s.get('title'), s['items'])
  elif k == 'table_wbs':
   totals = table_wbs(doc, s.get('title', 'Project Plan and Work Break Down List'), s['blocks'])
  elif k == 'table_summary':
   table_summary(doc, totals)
 doc.save(out)
 return out
if __name__ == '__main__':
 spec = json.load(open(sys.argv[1]))
 print(build(spec, sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
```