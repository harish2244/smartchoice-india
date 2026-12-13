# AI automation and monitoring

## AI editorial workflow
- Weekly GitHub Actions job selects one item marked Planned.
- OpenAI Responses API uses hosted web search to research current sources.
- One article draft is generated at a time.
- Draft must contain at least 700 words, a Sources section and at least four distinct source URLs.
- Passing the basic gate creates a pull request for editorial review; it is not published automatically.
- A draft is never evidence of product testing. No prices or product specs may be invented.
- The workflow remains inactive until OPENAI_API_KEY is stored as a GitHub Actions Secret.

## Required repository configuration
Secret:
- OPENAI_API_KEY — OpenAI API key. Never put it in source files or chat.

Optional variable:
- OPENAI_MODEL — model name. If omitted, the workflow uses gpt-6.3-astra.

## Cost controls
The scheduled workflow is limited to one run per week and one draft per run. API web search and model usage are billed separately from a ChatGPT subscription. Set an API monthly usage limit in the OpenAI Platform before enabling the secret. The workflow does not set or guarantee an account-level spending cap.

## Monitoring
The uptime monitor runs every six hours once SITE_URL is set as a repository variable. It currently checks HTTP availability only. Later monitoring should add page-level link checks, sitemap checks, Search Console data, analytics, affiliate click and conversion reporting, stale-price alerts and backups.

## Publishing policy
Initial drafts require review. Fully automatic publishing should only be enabled after repeated successful source audits, factual QA and stable production deployment. Auto-publishing unverified commercial claims would damage trust and search performance.
