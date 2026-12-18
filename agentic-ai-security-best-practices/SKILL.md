---
name: "agentic-ai-security-best-practices"
description: "Apply agent security and governance best practices (separate agents, agent identity, user federation, gateway, registry) whenever designing GCP, Azure or AWS agentic AI architectures, decks or SOWs."
---

# Agentic AI Security & Governance Best Practices (GCP / Azure / AWS)

Origin: distilled from a cloud-provider expert security review of a multi-agent data-insights solution (orchestrator + sub-agents, relational database backend, chat front end). The principles are cloud-neutral; the service names below map them to each OEM.

## When to use
Use whenever the user asks for an architecture, Solution Overview, SOW section, deck or review that includes AI agents, multi-agent orchestration, MCP servers, or agents reading enterprise data, on GCP, Azure or AWS. Also use when a customer InfoSec/CISO team raises questions on agents, identity, data access or visibility. Apply it on top of the drawio-architecture and sow-solution-sections skills (add the security layer to the diagram and a Security and Identity paragraph to the SOW).

## The 8 principles

1. **One agent = one deployable, registered unit.** Do not hide several sub-agents as in-process modules inside the orchestrator when they touch databases, MCP servers or external APIs. Deploy the orchestrator and each sub-agent as separate agents (own container, own identity, own logs/traces) and have the orchestrator call them over A2A. In-process sub-agents are acceptable only if they make no outside connections and permissions are tightly contained. Reason: isolation, per-agent least privilege, and the CISO can see every agent.
2. **Per-agent identity, not a shared service account.** Shared service accounts carry broad permissions. Give every agent its own agent identity with least-privilege, read-only access limited to the tables, tools and APIs that agent needs.
3. **Federate the end user's identity to the data layer (on-behalf-of).** The agent's own identity must never be what decides what a user sees. Use delegated or three-legged OAuth so the user's token and permissions flow user -> orchestrator -> sub-agent -> database, and row-level and column or table-level policies apply per user. Example: the agent can read 100 rows, the user is entitled to 10, the user gets 10.
4. **Combine row-level security with table/column scoping.** RLS covers rows only. If a customer worries that a question about one domain (for example issuance) must not reach another domain's tables (for example persistency), also scope each sub-agent's identity to its own tables or views.
5. **Registry for governance and visibility.** Register every agent, MCP server and API endpoint in the cloud's agent registry or catalog so there is one inventory that future projects reuse. Visibility (how many agents exist, who owns them) is usually the CISO's first question.
6. **Gateway for agent traffic.** Once agents talk A2A or call tools and MCP servers, route that traffic through an agent/AI gateway for network, IAM and policy enforcement. Treat the gateway as mandatory after splitting agents.
7. **Write down the ACL chain end to end.** In every architecture and workflow, state: the user's ACL, the orchestrator's ACL, each sub-agent's ACL, and how sub-agents impersonate the user and retrieve backend data. This is where the real security risk sits; the other components are routine.
8. **Keep the guard rails already worth having.** Prompt and response screening (injection and sensitive data), RBAC on roles, secrets in a secrets manager, central monitoring of which agents ran, golden-query validation for text-to-SQL, semantic cache. Optional later: admin-written semantic business policies translated into parameterized SQL.

Also: a context or metadata layer (data catalog) is worth building when there are many silos (about 10-15 or more); with 6-7 databases, connecting directly is fine. Do the security changes before going to production; treat optimizations as day-2/day-3.

## Service mapping by OEM (verify latest names before quoting; these products change quickly)

| Principle | GCP | Azure | AWS |
|---|---|---|---|
| Separate registered agents + A2A | Agent Runtime (Agent Engine), A2A | Foundry Agent Service, one agent per app/container | Bedrock AgentCore Runtime, one runtime per agent |
| Per-agent identity | Agent Identity (not default service account) | Microsoft Entra Agent ID / managed identity per agent | IAM role per agent (AgentCore Identity) |
| User federation (OBO / 3LO) | Agent Identity Auth Manager, 3-legged OAuth | Entra on-behalf-of flow | AgentCore Identity with OAuth / Cognito-IdP token exchange |
| Row/column control | DB row-level security, BigQuery row/column policies | SQL RLS, Fabric/Purview policies | Lake Formation row/column filters, Redshift/RDS RLS |
| Registry | Agent Registry | Entra Agent registry / Foundry agent catalog | AgentCore registry / catalog, Service Catalog |
| Gateway | Agent Gateway | API Management (AI gateway) | AgentCore Gateway, API Gateway |
| Prompt/response screening | Model Armor | Azure AI Content Safety, Prompt Shields | Bedrock Guardrails |
| Secrets | Secret Manager | Key Vault | Secrets Manager |
| Observability | Cloud Monitoring, Logging, Trace | Azure Monitor, App Insights | CloudWatch, AgentCore Observability |
| Semantic policies | Agent Platform semantic business policies | Purview / APIM policies | Guardrails + Lake Formation tags |

If a mapped service is not available for the customer's region or tier, say so and name the closest control.

## How to apply it

**Architecture (draw.io):** add a security and identity band or labelled flow: user -> IdP token -> bot/front end -> orchestrator agent -> sub-agents (each with its own identity badge) -> MCP/tools -> data store with RLS. Show registry and gateway as shared services, screening on input and output, secrets manager and monitoring. Show each sub-agent as a separate box, not nested in the orchestrator.

**Solution Overview / SOW:** include a short Security and Identity subsection stating per-agent identity, user identity federation, least-privilege read-only data access, registry, gateway, screening, and the ACL chain. Add prerequisites (IdP/OAuth app registration, database RLS policies, agent identities and IAM roles) and risks/assumptions (identity federation depends on customer IdP and DB support; RLS policy design is a customer data-owner input). Use the sow-solution-sections tone.

**Review mode:** when reviewing an existing design, produce a gap table: principle -> current state -> recommended change -> effort (day-1 before prod, day-2/3 later).

**Customer InfoSec Q&A:** answer the usual questions with the principles: why multiple agents vs one (isolation + identity), how users only see their data (federation + RLS + table scoping), how we see all agents (registry), how traffic is controlled (gateway).

## Deliverables to request from the customer or team
Architecture PDF, one-line description per block, and a step-by-step workflow from user to data retrieval with identity as the focus.