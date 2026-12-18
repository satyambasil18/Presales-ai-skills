---
name: "ai-usecase-customer-deck"
description: "Build a short, customer-facing .pptx deck (5-6 slides, on your company template) of AI/cloud use cases picked from your case-study tracker, with icons, infographics and metrics."
---

# AI use-case customer deck (5–6 slides)

Use whenever the user asks for a deck for a customer or prospect "in our template", or asks for "use cases we can share with <customer>". If the user has an approved reference deck, recreate new decks the same way.

## Rules from the user
- Final deliverable = native **.pptx built on the company template** (send with SendUserFile). Not a Slides artifact unless asked.
- 5–6 slides, crisp text, lots of icons and infographics, everything aligned on one grid.
- Use cases come **only from the case-study tracker**; pick the top 5–6 relevant to the customer's industry.
- Show customer names only where you are allowed to (check NDAs / reference permissions); otherwise use industry descriptors. Keep a list of customers that must never appear and exclude them.
- No internal wording on slides (no "Prepared for X", no sales intent in notes): the deck goes straight to the customer.
- Impact numbers only as written in the tracker; anything illustrative must be labelled "Illustrative". Never invent stats.
- Always render and visually check every slide, fix overlaps/wraps, then deliver.

## Where things live (configure for your setup)
| What | Where |
|---|---|
| Case-study tracker | an .xlsx / Google Sheet with one row per delivered project (Project, Use Case, Services, OEM, Type, Problem, Solution, Impact) |
| Company template | your branded .pptx template |
| Pitch / case-study decks | optional extra proof points |

Fill in your own file paths or Drive ids here before first use.

## Step 1 — Get the data
1. Download the tracker (e.g. Google Drive `download_file_content`, or read the local file). If the result is saved as base64 JSON, decode with python into `cs.xlsx` and read with openpyxl.
2. Match columns by header name (Project, Use Case, Services, OEM, Type, Problem, Solution, Impact, Comments), not by position. Filter by industry keywords (e.g. manufactur|plant|IoT|automo|EV|defect|maintenance|dealer|quotation|supply chain) and read Problem/Solution/Impact of the matches.
3. Optionally skim industry case-study decks for extra proof points.
4. Pick 5–6 strongest, relevant projects with quantified impact.

Example mapping for a manufacturing prospect: vision QC grading, industrial IoT on machines, vision defect detection, data agents on the warehouse, dealer KPI data lake, text-to-SQL, AI-assisted quotation, SOP chatbot in Teams, EV telemetry and battery-health prediction.

## Step 2 — Prepare assets (work dir in scratchpad)
- Download the template the same way → `t.pptx`. Inspect slide 1 first and note the logo picture, the title band shape and the title textbox name (example layout: logo top-right, black snipped-corner title band, title textbox with two runs — white text + accent red — DM Sans 32pt bold, slide 13.333 × 7.5 in).
- Duplicate slide 1 to N slides with the pptx skill's `scripts/add_slide.py base.pptx slide1.xml -o base.pptx` (repeat).
- Logo for dark cover: from `ppt/media/image1.png` crop to non-white bbox; make white variant (non-red pixels → white with alpha = darkness, keep red where r - max(g,b) > 60). Ratio ≈ 4.38:1.
- DM Sans for faithful renders: `npm i @fontsource/dm-sans`, convert the 400/500/700/800 `.woff` to `.ttf` with fontTools into `~/.fonts` (set name IDs 1/16 to "DM Sans"), `fc-cache -f`.
- Icons: node + `react-icons/lu` (Lucide) → `renderToStaticMarkup` → `sharp` PNG 256px, in 3 colours: `_w` #FFFFFF, `_r` #FF3030, `_d` #111111. Useful: LuFactory LuScanSearch LuActivity LuTruck LuStore LuCar LuCog LuCircleCheckBig LuCloudUpload LuBrainCircuit LuBellRing LuBatteryCharging LuRadar LuZap LuGauge LuCalculator LuChartColumnIncreasing LuBotMessageSquare LuDatabase LuLightbulb LuPhoneCall LuTarget LuRocket LuArrowRight.
- SVG infographics rendered to PNG with sharp. Use **real dash lengths, never `pathLength`** (sharp ignores it): ring 85% → circle r=72, dasharray `0.85*2π*72 2000`, rotate -90; gauge → arc `M30 200 A170 170 0 0 1 370 200`, dasharray `p*π*170 2000`, white needle; cover hero graphic of the industry's core object → concentric circles with a dashed tread ring (stroke-width 44, dasharray "34 14") and a red dotted data ring.

## Step 3 — Build with python-pptx on the duplicated template
Palette: RED FF3030 (swap for your brand accent) (small red text D61F1F), BLACK 111111, DARK2 1E1E1E, GRAY 4A4F57, LIGHT F4F5F7, BORDER E4E6EA, PINK FF8A8A (tags on dark), TINT FFF0F0. Font DM Sans everywhere. Margins 0.5in; content from y 1.7 to ≤ 6.65; footer y 7.02.

Helpers (keep these):
```python
def box(s,x,y,w,h,fill,line=None,radius=None,shape=None,lw=1.0): rounded rect when radius (adjustments[0]=radius/min(w,h)), no line unless given
def text(s,x,y,w,h,runs,size=14,color=BLACK,bold=False,align='l',anchor='t',spacing=None): textbox, all margins 0, word_wrap, runs = str | (str,{size,bold,color}) | '\n'
def icon(s,name,col,x,y,d); def icon_circle(s,name,x,y,d,bg,col,ratio=0.5,ring=None)  # OVAL + centred PNG
def shadow(shape,alpha=14): append a:effectLst/a:outerShdw blurRad 228600 dist 50800 dir 5400000 alpha
def set_title(s,a,b): the template's title textbox → runs[0].text=a (white), runs[1].text=b (red)
def subtitle(s,t): text at (0.5,1.12,10.3,0.4) 16pt GRAY
def footer(s,n): '<Company> – <tagline>  |  <website>' 10pt at (0.5,7.02) + page number '0n' bold right
def banner(s,y,label,body): TINT rounded bar full width h 0.72, red lightbulb icon circle, 14pt 'Opportunity at <Customer>:' bold + body (keep to ONE line, ~85 chars)
```
Titles ≤ 33 characters (band is 9.5in at 32pt), split as plain part + red highlight part.

Slide recipes (U1–U6):
1. **Cover (dark)** — remove all template shapes, full-bleed #111111 rect; white logo (0.6,0.62,w2.9); title 54pt bold two lines with first word red; 17pt subtitle; 3 icon chips (rounded pills DARK2, border 3A3A3A, red icon + 13pt white); industry hero graphic PNG right side (7.75,1.05,5.2²); footer line website | email. No "Prepared for".
2. **Value chain** — 5 columns; red icon circles d 1.05 with white ring + shadow on a light timeline bar through their centres; step number 01–05, stage title 15pt bold, 12pt grey description, customer-name pills (LIGHT, 11pt bold); dark bottom bar with icon for the extra GenAI point (one line).
3. **Case cards with metrics** — 3 white cards (shadow, BORDER line), black header (rounded top + square patch) with red icon circle, PINK tag "INDUSTRY · CLOUD", customer name 19pt white; 12.5pt description; 2 metrics each = big red 24pt number (box 1.6in) + 12pt label + progress bar (EEF0F3 track, red fill = upper end of range); opportunity banner.
4. **Process + illustrative visual** — 4 numbered step rows (LIGHT, red number circle, dark icon, title 15pt + 12pt desc) left; dark card right with gauge PNG + "62% asset life left" style caption labelled "OPPORTUNITY AT <CUSTOMER> · ILLUSTRATIVE"; row of 3 customer cards with red icon circles.
5. **Ring stats + dark cards** — 3 white cards with 85%-style ring PNG and number centred over it, red tag "CUSTOMER · CLOUD", description; 2 black cards with icon circles; opportunity banner.
6. **Top use cases + next steps** — 3×2 LIGHT tiles: black icon circle with red icon, red "01", title 15pt (≤ 22 chars), "Delivered for **Customer**", red "Fit: …" (one line); black next-steps band with pills "1 Discovery call → 2 Shortlist two use cases → 3 Scoped POC" (last pill red) and red arrow icons.

## Step 4 — QA and deliver
- Render: pptx skill `scripts/office/soffice.py --headless --convert-to pdf deck.pptx`, `pdftoppm -jpeg -r 80`, view every slide. Fix: wrapping titles/labels, numbers touching labels, banners spilling to 2 lines, uneven empty space, text over graphics.
- `scripts/office/validate.py deck.pptx --original t.pptx` must pass; grep slide text for "Prepared for" and for any excluded customer names.
- Copy to `<Company>_<Topic>_<Customer>.pptx`, SendUserFile, then a short summary (slides list, anything illustrative).