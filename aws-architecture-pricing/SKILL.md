---
name: "aws-architecture-pricing"
description: "Price an AWS architecture or SOW service list with the AWS Pricing MCP, state assumptions, and produce a monthly cost table plus a Pricing Calculator checklist. Use for AWS cost, MRR or BOM requests."
---

# AWS architecture pricing

Use when the user asks for AWS cost, monthly run cost, MRR, a BOM, or a price check on an architecture, diagram or SOW service list.

## Prerequisite
The AWS Pricing MCP server (awslabs.aws-pricing-mcp-server) should be connected. It reads the AWS Price List API, which is free but needs valid AWS credentials. If its tools are missing or return credential errors, say so in one line, ask the user to refresh the AWS profile and restart Claude, and continue with clearly labelled estimates from public pricing pages. Never present an estimate as a looked-up price.

## Steps
1. **Inputs**: list every billable service from the diagram or SOW, the region (default: the AWS region closest to the customer; state it), and the usage the user gave. If usage is missing, state the assumption instead of asking more than one question.
2. **Look up unit prices** with the Pricing MCP for each service in the chosen region (for example Fargate vCPU-hour and GB-hour, Lambda requests and GB-seconds, DynamoDB on-demand, SQS, S3, API Gateway, AppSync, MediaConnect, Transcribe, Bedrock per model, NAT Gateway, CloudWatch, KMS, Secrets Manager, WAF). Record the price, unit and region used.
3. **Compute** monthly cost per service with the formula shown, run the arithmetic in code, then total.
4. **Flag non-AWS charges** separately (for example a third-party speech API billed by its vendor) and never add them into the AWS total.
5. **Flag region gaps**: if a model or service is not available in the region, or is only available through cross-Region inference, say so and price the available option.
6. **Output**: one table (Service, Unit price, Assumed usage, Monthly USD), a total, a short assumptions list, and a Pricing Calculator checklist (service, region, usage inputs) the user can enter at calculator.aws to get a shareable link. The MCP does not create calculator links.
7. **Check**: re-add the total, confirm every service on the diagram has a row, and confirm every price has a source (MCP lookup or named page).

## Rules
- Use USD unless asked otherwise; state any local-currency conversion rate used.
- Prices change: put the lookup date in the output.
- Keep usage assumptions generic unless the user supplies numbers.
- Do not mention the SOW or customer names in vendor-facing text unless asked.