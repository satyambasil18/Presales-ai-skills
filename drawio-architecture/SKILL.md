---
name: "drawio-architecture"
description: "Create draw.io (.drawio) solution architectures for AWS, Azure, GCP, Databricks, Snowflake or hybrid in a clean house style (input → cloud/ISV processing groups → output), from simple LLM chatbots to agentic, multimodal and ML systems, single or multi-phase, plus the Solution Overview."
---

# draw.io architecture – house style

Use this whenever the user asks for an architecture / draw.io / solution diagram. Default deliverable:
1. one `.drawio` file (one page per phase when phases are asked for, plus an "All Phases" page), and
2. a **Solution Overview** in the reply, written in the SOW tone (see "Solution Overview" below).
If the user also asks for SOW sections (implementation overview, testing approach, risks & assumptions, effort
table …), build the diagram first, then follow the **sow-solution-sections** skill with the same design.

The style below is reverse-engineered from a set of production presales reference diagrams. Never deviate from it
unless asked (or replace it with your own reference style).

## Workflow
1. **Understand the problem**: inputs (who/what sends data), the processing, the outputs/consumers, phases,
   POC vs production, compute preference (serverless vs server-based), region, existing customer systems.
   Ask at most one short question only if the cloud/OEM is unknown; otherwise assume and state it.
2. **Confirm current service names** with a quick web search for anything that may have been renamed or
   launched recently (names in "Service map" are as of mid-2026 – verify, e.g. Microsoft Foundry, Amazon
   Quick Suite, Bedrock AgentCore, Vertex AI Agent Engine, Lakeflow, Cortex Agents). Use the newest official name.
3. **Design on paper**: list the numbered capability groups in flow order (①…⑨), the nodes in each, and
   every edge with a 1–2 word label. Apply the layout recipe below.
3b. **Dry-run and harden** (see "Dry run, risks and hardening" below; applies to AWS, Azure, GCP, Databricks,
   Snowflake and hybrid designs): trace one unit of work per input path, list failure scenarios, edge cases,
   model risks, security and the mandatory networking for the chosen platform, decide the handling for each,
   and change the design before drawing. Add the nodes that the handling needs (dead-letter path,
   reconciler/watchdog, alerts, network boundary, identity, edge firewall, key management, secrets).
4. **Write a build script** using the engine in Appendix A (copy `scripts/drawarch.py` into the working directory once per session;
   it needs only Python 3 + Pillow, and `npm` for vendor logos). Build → read `validate()` problems →
   fix slots/labels → rebuild until it prints CLEAN. Then open the preview PNG and look at it: fix anything
   ugly (long detours, crowded hubs, crossings) and compare `stats()` between variants; lower bends/crossings wins.
5. **Icons**: use catalog keys (`aws.*`, `azure.*`, `gcp.*`, `logo.<simple-icons slug>`). For a service not in
   the catalog call the draw.io MCP `search_shapes` tool (if available) and pass its style as
   `'style:<style string>'`; otherwise use the closest catalog icon and name the service exactly in the label.
6. **Deliver**: send the `.drawio` (SendUserFile); optionally render one page with draw.io `create_diagram`
   so the user sees it. Reply with the Solution Overview, one line on what the diagram shows, and the hardening notes below (keep
   them crisp; a table works well for failure scenarios).
   - **What the dry run changed** (design corrections, for example a queue moved after the streaming service).
   - **Risks and how each is handled**, in five parts: failure scenarios, edge cases, model risks, security,
     networking (POC versus production).
   - **Open points to confirm** with the customer or by checking quotas, regions, data residency, legal or
     licensing terms and cost impact. Do not send
   the preview PNG as a deliverable (it is a layout sketch with placeholder icons).

## Dry run, risks and hardening (do before building the diagram; every platform)
A diagram that only shows the happy path is not final. This applies to AWS, Azure, GCP, Databricks, Snowflake
and hybrid designs alike. Before drawing, trace one unit of work (one chunk, file, request, event or batch)
through every input path end to end, noting latency, ordering, where state lives and where data is stored. Then
walk the five lists below, decide the handling for each item, and let the handling change the architecture.
Keep this analysis for the reply; the diagram only shows the nodes it needs. Use the chosen platform's own
service names (see the table under item 5 and the Service map) and verify them by search.

1. **Failure scenarios** – a stream, connection or session drops or hits a service time limit; a worker, task,
   job or cluster fails or never starts; a model or API is throttled or errors; duplicate or out-of-order
   messages; poison messages; a user forgets to switch an on-demand resource off (runaway cost); a downstream
   write fails. Typical handling: reconnect with backoff and session rotation, retries then a dead-letter path,
   idempotent conditional writes, ordering per source or key, a reconciler (desired state = actual state) for
   on-demand compute, heartbeats, maximum run time, budget alarms and alert notifications, graceful degradation
   (show the raw result first, enrich later), quarantine of bad records instead of failing a whole batch.
2. **Edge cases** – empty, silent or very short input; null, malformed or schema-drifted records; music or noise;
   wrong or mixed language; unsupported or corrupt files, missing tracks, size or duration limits; late or
   out-of-order data; unreliable third-party sources (for example a downloader blocked from cloud IPs) with a
   fallback such as manual upload; concurrent edits by users versus late pipeline writes (keep machine and
   edited values separate, version them); clock and timestamp drift or resets; export formats (Unicode, long
   lines).
3. **Model risks** (any LLM, speech, vision or ML step on any platform) – hallucination or over-editing,
   refusals on sensitive content, prompt injection from the input data, language-ID errors, low-confidence
   output, quota and throughput limits, cost per call, region or cross-Region data processing, model drift for
   classic ML. Typical handling: constrained prompt and temperature 0, treat input as delimited data, no tools
   for the function, output validation with a fallback to the raw result, confidence flags shown to users,
   store raw and enhanced results side by side, skip calls for empty input, request quota increases early,
   monitor drift.
4. **Security** – identity and roles (user pool, SSO, JWT or token validation, per-role permissions) and an
   audit record of who started, stopped or edited; a web application firewall and rate limits on the public
   entry; encryption at rest and in transit, with customer-managed keys where required; secrets in the
   platform's secret store; least-privilege roles or managed identities per component; no inbound access to
   compute; isolation and limits for processing untrusted uploads; plain-text rendering of untrusted text in
   the UI; logs without sensitive content; retention (lifecycle, TTL); data residency; data-level access (row
   or column security, catalog permissions) where the platform has it.
5. **Networking – what is mandatory to enter the cloud or platform** (state POC and production separately):
   - A private network is needed only where compute runs inside one (containers, VMs, Kubernetes, clusters);
     serverless functions stay outside it unless they must reach private resources. Always state the subnets
     and the firewall rule (default: no inbound).
   - POC: public subnets with public IPs and no inbound rules, plus the free private routes to storage and
     database services; no NAT, no private-link endpoints, no load balancer.
   - Production: private subnets with NAT and a fixed public IP when the customer must allow-list the source IP;
     private endpoints only if traffic must stay private; NAT does not stop third parties from blocking cloud IP
     ranges.
   - Inbound only when a source pushes to us: UDP or SRT listener mode needs a network (layer-4) load balancer
     with static IPs (caller mode needs nothing inbound); an application (layer-7) load balancer is for HTTP
     containers only; web UI and API enter through the CDN, API gateway and web application firewall.
   - Hybrid or on-premises integration adds VPN or a dedicated circuit; otherwise they are never needed. Add DNS
     and certificates only when a custom domain is required.
   - Show the network boundary on the diagram around the compute groups, labelled with the subnet type and the
     firewall rule.

   Platform names to use:

   | Item | AWS | Azure | GCP | Databricks | Snowflake |
   |---|---|---|---|---|---|
   | Network boundary | VPC, subnets, security groups | VNet, subnets, NSG | VPC, subnets, firewall rules | Workspace in your VPC/VNet (secure cluster connectivity, no public IPs) | Account network policy |
   | Stable egress IP | NAT gateway + Elastic IP | NAT Gateway + public IP | Cloud NAT + static IP | NAT on the workspace network | Network rules / external access integration |
   | Private access | Gateway and interface endpoints (PrivateLink) | Private Endpoints (Private Link) | Private Google Access, Private Service Connect | Private Link (front end and back end), serverless network connectivity config | PrivateLink |
   | Layer-4 / layer-7 LB | NLB / ALB | Standard Load Balancer / Application Gateway | Network LB / Application LB | n/a (apps via Databricks Apps) | n/a |
   | Web entry | CloudFront, API Gateway, WAF | Front Door, API Management, WAF | Cloud Load Balancing, API Gateway or Apigee, Cloud Armor | IP access lists, SSO | Network policy, SSO |
   | Hybrid | VPN, Direct Connect | VPN Gateway, ExpressRoute | Cloud VPN, Interconnect | via the host cloud | via the host cloud |
   | Dead-letter path | Queue DLQ | Service Bus dead-letter | Pub/Sub dead-letter topic | Job retries + quarantine table | Task retries + error table |
   | Cost guard | Budgets | Cost Management budgets | Billing budgets | Budget policies, cluster policies | Resource monitors |

Also check these while dry-running:
- **Orchestration**: do not add a workflow engine (Step Functions, Durable Functions or Logic Apps, Workflows,
  Lakeflow Jobs, Snowflake Tasks) unless there is long multi-step state, human approval or large fan-out; a
  queue plus functions and an event service is usually enough. A streaming service cannot sit behind a queue
  (audio goes straight to it), so queue its text output instead.
- **Verify service facts** by web search before relying on them: region availability for the exact product (a
  service's standard and specialised variants can differ), streaming versus batch support by language or
  feature, quotas, and session or file limits. Quote what you found and mark anything unconfirmed as an open
  point.
- **Cost guards**: on-demand resources need a stop path, a maximum run time and a budget alarm.

## House style (non-negotiable)
- Canvas reads **left → right**: Inputs column (dashed boxes, x=20, w=210, actors/source icons) →
  **cloud boundary** (AWS: `aws4.group_aws_cloud_alt`, dark #232F3E 2.5px, label "AWS Cloud"; Azure: black
  2.5px rectangle + Azure cloud icon + "Microsoft Azure" in #00A3E0; GCP: #4285F4; Databricks #FF3621;
  Snowflake #29B5E8) → Outputs column (dashed boxes, users/consumers) → flow legend under the boundary.
- Inside the boundary: **numbered capability groups** in 1–3 rows, all rows right-aligned. Group = rounded
  rect (arcSize 2), bold 13px title at top-left after a **black 26px number badge**. Default style is the
  outline look: no fill, black **dotted** border (`dashPattern=1 4`, 2px). Tinted look on request
  (`tone=teal|blue|grey|purple|orange`: teal = ingestion/knowledge, blue = portals/apps, grey = processing).
- Optional inner boundary: Azure **VNet / private endpoints** box, AWS VPC, **Databricks workspace**,
  **Snowflake account**, on-prem (`d.boundary(...)`).
- A **Security & Operations** band along the bottom inside the boundary: 40px icons evenly spaced
  (WAF, KMS/Key Vault, Secrets, IAM/Entra, CloudWatch/Monitor, CloudTrail, Guardrails/Model Armor, observability).
- Icons 56px (main), 44px (small helpers), 48px actors, 40px ops. Label = **bold 12px service role name**
  + grey 10px subtitle line(s) (`#555555`) with the **actual service + compute** (e.g. "Lambda • serverless",
  "ECS Fargate", "EC2 g6e.xlarge • GPU", "Functions • Flex Consumption", "Cloud Run • serverless",
  "serverless SQL warehouse", "Snowpark Container Services • GPU pool"). Name models explicitly
  ("Claude Sonnet + Guardrails", "GPT-5 • model router", "Gemini 2.5 Flash").
- Labels sit **above** icons in a group's first slot row and **below** in later rows; arrows never connect on
  the label side (the engine enforces this). Use `label='left'|'right'` for nodes in a vertical chain.
- Edges: orthogonal, square corners, 1.8px #2B2B2B, bold 11px label on white. Request/response =
  **double-headed**. **Dashed `8 6`** = trigger / auth / async / optional / deploy (say which in the legend).
  Every edge gets a short verb/noun label except obvious hops.
- Agent → many tools: **one** edge from the agent to the Tools group ("tool calls (parallel) / results"),
  then individual edges from each tool to its backend (fan-out pattern).
- Legend: one bold flow line ("Flow: ① … → ② … | - - ► dashed = auth") or numbered items (Azure style).
  Group numbers must match the Solution Overview numbering.
- No overlaps of icons, labels, group titles or edges; no edge through an icon; no label on top of another.

## Layout recipe (do this before coding)
- Row 1 = the main data / ingestion path, left→right. Row 2 = the user-facing path (portal → API → agent/
  service → knowledge/tools) and audit/insights. Put outputs/consumers on the right edge aligned with the
  node that feeds them (`align=`), inputs on the left aligned with their first cloud node.
- In each group use slot grid `(r, c)`: r = 0..2 rows (160px pitch), c = 0..cols-1 (≥230px pitch,
  widened automatically for long labels; fractional c like 1.5 allowed). Keep the main chain on r=0,
  helpers on r=1 directly under the node they serve (vertical edge, no bends).
- Put the LLM / model **in the same column or row** as the orchestrator that calls it; put memory/history
  directly below; put guardrails/safety beside. Never hang more than ~3 edges on one side of a node.
- Same-row neighbours connect horizontally; same-column neighbours vertically. If an edge needs >2 bends,
  move a node rather than accept the detour.
- Cross-group edges should leave/enter through the gaps between groups (25px horizontal, 60px vertical).
- 5–7 groups is typical; ≤ 8 nodes per group; split very large systems into phase pages.

## Patterns → groups (adapt names to the problem)
- **RAG / LLM chatbot**: ① Document Ingestion (storage → parser/OCR → chunk/embed) ② Knowledge Index
  (vector store) ③ Portal/Channel (CDN/Front Door/Teams → API gateway → auth) ④ Q&A Service (orchestrator,
  LLM, guardrails, history) ⑤ Insights & Audit (logs, dashboards).
- **Agentic / multi-agent**: add ⑥ Agent Tools (MCP tools / action groups each with its backend), agent
  runtime + memory + gateway (AgentCore Runtime/Gateway/Memory, Foundry Agent Service, Vertex AI Agent Engine,
  Agent Bricks, Cortex Agents), human-in-the-loop queue, observability.
- **Multimodal**: separate ingestion sub-pipelines for documents / video (audio + keyframes → STT) / images /
  Excel, and a query-media pre-processing subgroup (`d.subgroup`).
- **IDP / document processing**: intake → OCR/extraction (Textract/BDA, Document Intelligence, Document AI)
  → LLM field extraction → validation/human review → system of record → notifications.
- **Classic ML**: data sources → lake/feature store → training (notebooks, pipelines, GPU compute) → model
  registry → endpoint/batch inference → monitoring/drift → consumers; dashed "deploy" and "monitor" edges.
- **Analytics / text-to-SQL / BI copilot**: sources → ingestion/ELT → curated mart + semantic layer/catalog →
  agent with SQL tools + RLS/entitlements → charts/reports → Teams/portal.
- **Streaming / IoT**: devices/PLC → IoT/stream ingest → stream processing → hot store + lake → alerts/ML.

## Service map (mid-2026 names – verify) and engine keys
| Need | AWS | Azure | GCP | Databricks | Snowflake |
|---|---|---|---|---|---|
| LLM | Amazon Bedrock (Claude, Nova) `aws.bedrock` | Microsoft Foundry Models / Azure OpenAI `azure.foundry_models`/`azure.openai` | Vertex AI Gemini `gcp.vertex_ai` | Mosaic AI Model Serving / AI Gateway | Cortex AI (AISQL) |
| Agent runtime | Bedrock AgentCore `aws.agentcore` | Foundry Agent Service `azure.foundry_agent` | Vertex AI Agent Engine + ADK | Agent Bricks / Agent Framework | Cortex Agents, Snowflake Intelligence |
| Vector / search | Bedrock Knowledge Bases, S3 Vectors `aws.s3_vectors`, OpenSearch Serverless `aws.opensearch` | Azure AI Search `azure.ai_search` | Vertex AI Search / Vector Search, AlloyDB pgvector | Mosaic AI Vector Search | Cortex Search |
| OCR / IDP | Textract, Bedrock Data Automation | Document Intelligence `azure.doc_intel`, Content Understanding | Document AI | ai_parse_document | Document AI |
| Speech | Transcribe | AI Speech `azure.speech` | Speech-to-Text | – | – |
| Serverless compute | Lambda, Fargate | Functions (Flex), Container Apps | Cloud Run (+ functions) | serverless compute / Jobs | Snowpark |
| Server/GPU compute | EC2, EKS, SageMaker AI | VMs, AKS, Azure ML compute | GCE, GKE | classic clusters / GPU | Snowpark Container Services |
| Orchestration | Step Functions, EventBridge | Durable Functions, Logic Apps, Event Grid | Workflows, Cloud Tasks, Scheduler | Lakeflow Jobs | Tasks, Dynamic Tables |
| ML platform | SageMaker AI (Pipelines, Registry) | Azure Machine Learning `azure.aml` | Vertex AI Pipelines/Registry | MLflow 3, Feature Store, UC models | Snowflake ML |
| Data / lake | S3, Glue, Athena, Redshift, Lake Formation | ADLS/Blob, Data Factory, Fabric/OneLake | GCS, BigQuery, Dataflow, Dataplex | Lakeflow Connect/Declarative Pipelines, Unity Catalog, Delta | Openflow, Snowpipe, Horizon |
| App DB | Aurora Serverless v2, DynamoDB | Cosmos DB, PostgreSQL | AlloyDB, Cloud SQL, Firestore | Lakebase | Hybrid tables / Postgres |
| BI | Amazon Quick Suite (Quick Sight) `aws.quick` | Power BI `azure.power_bi` | Looker | AI/BI Dashboards & Genie | Snowflake Intelligence, Streamlit |
| Edge / API / auth | CloudFront, API Gateway, Cognito, WAF | Front Door, API Management, Entra ID | Load Balancer, Apigee, Cloud Armor, IAM | Databricks Apps, SSO | – |
| Guardrails / ops | Bedrock Guardrails, KMS, Secrets Manager, CloudWatch, CloudTrail, Macie | Content Safety, Key Vault, Monitor, App Insights, Defender | Model Armor, Sensitive Data Protection, KMS, Secret Manager, Logging | UC, system tables | Horizon, Trust Center |

Databricks / Snowflake run **on** a hyperscaler: draw the hyperscaler boundary (`Diagram('aws'|'azure'|'gcp')`)
with an inner `d.boundary('Databricks Workspace (serverless compute plane)', [...], kind='platform',
logo='logo.databricks')`; use `logo.databricks` / `logo.snowflake` for platform-native components and
hyperscaler icons for storage/IAM/KMS/networking. Use `Diagram('databricks'|'snowflake')` only when the
diagram is platform-only. Other brands: any simple-icons slug, e.g. `logo.salesforce`, `logo.sap`,
`logo.whatsapp`, `logo.postgresql`, `logo.apachekafka` (engine downloads simple-icons via npm on first use).

Catalog keys – AWS: lambda ec2 ecs fargate eks batch app_runner amplify bedrock agentcore sagemaker
textract comprehend transcribe translate polly rekognition kendra lex sm_model sm_notebook sm_train s3 bucket
s3_vectors dynamodb aurora rds elasticache neptune opensearch redshift athena glue emr kinesis msk
lake_formation quicksight quick step_functions eventbridge scheduler sqs sns api_gateway appsync ses
end_user_messaging connect transfer_family cloudfront cognito waf kms secrets_manager macie guardduty iam
cloudwatch cloudtrail iot_core iot_sitewise greengrass user users auth_user documents email mobile client
datacenter plc. Azure: foundry foundry_models foundry_agent foundry_iq openai aml aml_train doc_intel speech
language vision content_safety translator bot ai_services ai_search video_indexer functions app_service
container_apps aks vm acr blob adls cosmos sql postgres redis data_factory synapse databricks event_hubs
stream_analytics purview apim ai_gateway logic_apps service_bus event_grid queue front_door app_gateway
private_link firewall entra managed_identity key_vault sentinel defender monitor app_insights log_analytics
power_bi power_apps power_automate copilot_studio iot_hub user. GCP (gcp3 stencils): vertex_ai bigquery
cloud_run gke gcs alloydb cloud_sql spanner compute_engine apigee scc – everything else via `search_shapes`.

## Multi-phase requests
- Build one `Diagram` per phase and save them as pages of one file: `save_pages(path, [p1, p2, all])`.
- Phase page N shows that phase's new groups normally and the reused earlier capability as a group titled
  "Knowledge Index (Phase 1)" etc. Page names: "Phase 1 – <name>", "Phase 2 – <name>", "All Phases".
- "All Phases" page: later-phase groups get `phase=True` (dashed 8 6) and a title prefix "Phase 2 – …";
  legend uses numbered items that name the phase ("8 – Phase 2: custom ML defect model").
- The Solution Overview and SOW sections keep the same phase split and numbering.

## Engine API (Appendix A)
```python
from drawarch import Diagram, save_pages
d = Diagram('aws', name='Customer UC1 - Quote Intelligence (AWS)', title=None, theme='dotted')  # 'tinted'
r1 = d.row(icon_rows=2); r2 = d.row(icon_rows=2)
d.group(r1, 'g1', 'Quote Intake', cols=2)                 # num auto 1,2,3… or num=…; tone=…; phase=True
d.node('bkt', 'g1', 0, 0, 'aws.bucket', 'Quotation Bucket', 'S3')       # (row, col) slot; sub str|list
d.node('cog', 'g3', 1, 1, 'aws.cognito', 'Cognito', 'SSO', size='small', label='bottom')
d.actor('docs', 'in', 'Quotations', 'aws.documents', 'Vendor Quotes', 'PDF • Excel', align='bkt')
d.actor('mgmt', 'out', 'Management', 'aws.user', 'Price Dashboards', 'trend', align='qs')
d.edge('docs', 'bkt', 'upload'); d.edge('api', 'cog', 'auth', dashed=True); d.edge('rt', 'rag', 'Q&A', both=True)
d.edge('agent', 'g6', 'tool calls (parallel) / results', both=True)    # edge to a whole group
d.subgroup('Query media pre-processing', ['mb', 'mx', 'stt'])
d.boundary('Virtual Network (Private Endpoints • Managed Identity)', ['g2', 'g3'], kind='vnet')
d.ops([('aws.waf', 'AWS WAF'), ('aws.kms', 'AWS KMS'), ('aws.cloudwatch', 'CloudWatch', 'logs • alarms')])
d.legend(flow='Flow: ① … → ② …', dashed='trigger / auth')    # or items=[(1,'…'),(2,'…')]
problems = d.build('out.drawio', 'preview.png'); print(problems or 'CLEAN', d.stats())
```
`build()` lays out, routes every edge (orthogonal, explicit waypoints, avoiding icons/labels/titles),
validates and writes XML that draw.io opens directly. `validate()` reports: icon/label overlaps, labels
spilling out of groups or the ops band, groups/boxes overlapping, edges crossing icons or labels, edges
running on top of each other, edge labels colliding. Fix every item before delivery.

## QA checklist (before sending)
- [ ] `build()` returns no problems; preview PNG checked by eye; bends/crossings minimised.
- [ ] Every node label names the real service + compute/runtime; model names explicit; latest service names.
- [ ] Input → process → output reads left→right; numbers ①… follow the workflow and match the legend.
- [ ] Security & Operations band present; dashed edges explained in the legend.
- [ ] Phases: one page per phase + All Phases page when asked.
- [ ] No customer-internal phrasing on the diagram (it goes to the customer).
- [ ] Dry run done on every input path for the chosen platform; failure, edge-case, model-risk, security and
      networking handling decided and reflected in the nodes (dead-letter path, reconciler, alerts, identity,
      edge firewall, key management, secrets, network boundary).
- [ ] Networking stated for POC and production using the platform's own names (network, subnets, NAT, private
      endpoints, inbound, load balancer) and shown as a boundary; no load balancer, NAT or private endpoint drawn
      unless it is needed.
- [ ] Service facts (region, streaming support, quotas, limits) verified by search; unconfirmed items listed as
      open points; the reply contains the Risks and how each is handled section.

## Solution Overview (reply text, SOW tone)
Heading "Solution Overview", then "The architecture workflow contains the following steps:" and numbered
steps grouped under bold phase headers ("**Phase 1 – Multimodal Ingestion & RAG Foundation**"). One or two
plain sentences per step, in data-flow order, each naming the exact services, models and compute
("An Azure Function (Ingestion Router) consumes the queue message, determines the file type and action …").
Refer to the client as "the Customer" (capital C). Last step covers security & observability (Key Vault /
KMS, Managed Identity / IAM, Monitor / CloudWatch). Close a phase with "Phase 1 concludes with …" when
phases exist. For full SOW sections use the **sow-solution-sections** skill.

## Appendix A – drawarch.py

The engine lives in `scripts/drawarch.py` next to this file. Copy it into the working directory verbatim, then import it.
