---
name: "ai-discovery-copilot"
description: "Prep, run and follow up AI/ML presales discovery calls: decode customer statements, pick the pattern, generate prioritised questions, score readiness and draft the pre-SOW questionnaire."
---

# AI Discovery Copilot

Use when the user is preparing for, is in the middle of, or has just finished an AI/ML/GenAI discovery call with a customer, or asks what to ask a customer next.

## Reference material (read first if available)
- Your AI/ML solutions architect handbook (discovery and pattern chapters), if you keep one.
- A discovery question bank (suggested tabs: Question Bank, Decoder, Service Map, Pattern Picker, Readiness Scorecard).
- Your own delivered use cases, case-study tracker and SOW tracker for similar-customer examples.

## Mode 1: Before the call (prep)
Inputs: customer, industry, stated request, attendees, known stack.
1. Research the company briefly (business lines, news, cloud/data stack signals).
2. Give 3 likely real pain points behind the stated request.
3. Give a pattern hypothesis (prompt app, RAG, Text-to-SQL, IDP, voice/PCA, CV, classical ML, hosting/fine-tune, agentic, AIOps) plus alternatives.
4. List the 15 questions to ask, in call order, P0 first, pulled from the question bank (universal layers 1-5 + the pattern's rows). Use the IDs.
5. Give 5 statements the customer is likely to make, each with its meaning and the next question (Decoder style).
6. Name 2 similar delivered use cases to mention (customer names only where reference permission exists).
7. List red flags to watch for.

## Mode 2: During the call (live decode)
Input: a customer statement. Reply in at most 5 bullets: what it likely means, 3 follow-up questions, and how each answer changes the architecture. Keep it short enough to read mid-call.

## Mode 3: After the call
Input: notes or transcript.
1. Write the MoM: the problem in the customer's numbers, current process, users, data, platform, constraints, decisions and next steps.
2. Score the 6 readiness dimensions (business clarity, data, platform/infra, security and compliance, skills and ops, sponsorship and budget) 1-5, with evidence for each, and recommend the next step (workshop / readiness sprint / scoped POC / pilot).
3. Draft the pre-SOW questionnaire in this format: ID, category, question, why it matters, impacted SOW section, priority P0/P1/P2, proposed baseline (our hypothesis), customer response, owner, status, notes. Put open P0s first and call out contradictions between stakeholders.
4. Convert open P0s into SOW prerequisites, assumptions or risks.
5. Offer next: drawio-architecture (house style + Solution Overview) and sow-solution-sections.

## Rules
- Work bottom-up: business, then use case, then data, then platform, then operations. Don't name services until pain, users, data and the success metric are known.
- Always separate 'cannot leave premises' from 'cannot leave the country' from 'no public internet'.
- Check API readiness for any agentic use case, and whether labelled data exists for any ML or CV use case.
- Don't state compliance conclusions. Ask which regulations apply (data protection laws, financial, health or industry regulators, cyber-security mandates in the customer's country) and design supporting controls.
- Verify recently renamed service names (e.g., Vertex AI is now Gemini Enterprise Agent Platform; Azure AI Foundry is now Microsoft Foundry; Snowflake Intelligence is now Snowflake CoWork) before using them in customer documents.