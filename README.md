# AI Agents

Maintained by Ahmed Raoofuddin.

n8n workflows for enterprise automation. The kind of stuff finance teams, consultants, and IT ops actually need - invoice processing, approval flows, support ticketing, CRM enrichment, audit trails.

---

## Enterprise Showcase

Most automation demos show a happy path: trigger fires, magic happens, done. Real enterprise work is messier. You need validation before anything touches your systems. You need approvals because not everything should be automatic. You need logging because someone will ask what happened six months from now.

### The Pattern

Every workflow in this repo follows a variation of this flow:

```
Trigger --> Validate/Enrich --> AI Step (optional) --> Route/Approve --> Store --> Notify --> Log
```

**Trigger**: Webhook, email, file drop, schedule, Slack message, form submission. Something kicks it off.

**Validate/Enrich**: Check the input. Is this a valid invoice? Is this lead in our CRM? Pull in context from other systems.

**AI Step**: Classification, extraction, summarization, drafting. Not always needed, but when it is, it sits here.

**Route/Approve**: Send to the right person or team. Wait for approval if the action is sensitive. Human-in-the-loop when it matters.

**Store**: Write to database, update CRM, save to Drive. The system of record gets updated.

**Notify**: Slack message, email, webhook callback. Tell someone what happened.

**Log**: Every step should be traceable. If something fails, you need to know where and why.

### Why Enterprise Cares

If you have worked in a regulated industry or a company with more than 50 people, you know the drill:

**Controls and approvals** - Not everything should auto-fire. AI-drafted emails need a human eye before they go to clients. Expense reports over a threshold need manager sign-off. Support tickets with PII need special handling.

**Audit trails** - When compliance asks "who approved this invoice on March 3rd", you need an answer. Logging is not optional.

**Least privilege** - Workflows should only access what they need. Separate credentials for read vs write. No blanket admin tokens.

**Retries and error handling** - Webhook failed? Retry with backoff. API rate limited? Queue and retry. Malformed input? Log it, alert someone, do not silently fail.

**PII handling** - If customer data flows through, you need to know where it goes. Some workflows strip PII before sending to external APIs. Others route PII-containing requests to separate queues.

**Separation of duties** - The person who submits an expense should not be the person who approves it. Workflows can enforce this.

---

## Real Scenarios

These are not hypotheticals. Each links to an actual workflow in this repo.

### 1. Invoice Processing with Approval

A PDF invoice arrives via email or upload. The workflow extracts line items, totals, and vendor info using LlamaParse and OpenAI. It validates against expected vendors and flags anomalies. If the amount exceeds a threshold, it routes to a manager for approval before posting to the ERP.

**Flow**: Email/Webhook --> Extract (LlamaParse + OpenAI) --> Validate --> Route for Approval --> Post to ERP --> Notify --> Log

**Workflow**: [Invoice data extraction with LlamaParse and OpenAI](./PDF_and_Document_Processing/Invoice%20data%20extraction%20with%20LlamaParse%20and%20OpenAI.json)

---

### 2. Support Ticket Triage with Sentiment

Customer messages a Slack channel. The workflow creates a Linear ticket, uses OpenAI to classify urgency and sentiment, and routes to the right team. Angry customers get escalated. Technical issues go to engineering. Billing questions go to finance. Sentiment is tracked over time to spot patterns.

**Flow**: Slack Message --> Create Ticket (Linear) --> Classify (OpenAI) --> Route by Category --> Track Sentiment --> Notify Team

**Workflow**: [Customer Support Channel and Ticketing System with Slack and Linear](./Slack/Customer%20Support%20Channel%20and%20Ticketing%20System%20with%20Slack%20and%20Linear.json)

**Related**: [Sentiment Analysis Tracking on Support Issues with Linear and Slack](./Slack/Sentiment%20Analysis%20Tracking%20on%20Support%20Issues%20with%20Linear%20and%20Slack.json)

---

### 3. Lead Qualification with CRM Update

New lead comes in via web form or ERPNext. The workflow enriches with company data, uses AI to score fit based on your ICP, and routes qualified leads to the right sales rep. Unqualified leads get a polite auto-response. Everything logs back to the CRM with a full activity trail.

**Flow**: Form/Webhook --> Enrich (Company Data) --> Score (OpenAI) --> Route to Rep or Auto-Respond --> Update CRM --> Notify

**Workflow**: [AI-Driven Lead Management and Inquiry Automation with ERPNext](./OpenAI_and_LLMs/AI-Driven%20Lead%20Management%20and%20Inquiry%20Automation%20with%20ERPNext%20%26%20n8n.json)

**Related**: [Qualify new leads in Google Sheets via OpenAI](./Google_Drive_and_Google_Sheets/Qualify%20new%20leads%20in%20Google%20Sheets%20via%20OpenAI_s%20GPT-4.json)

---

### 4. Email Response with Human-in-the-Loop

Inbound email arrives. AI drafts a response based on context and your knowledge base. But it does not send automatically - it routes to you for review. You approve, edit, or reject. Approved responses go out. Rejected ones get flagged for manual handling. Every decision is logged.

**Flow**: Email In --> Draft Response (OpenAI) --> Queue for Approval --> Human Review --> Send or Reject --> Log Decision

**Workflow**: [AI-powered email processing autoresponder and response approval](./Gmail_and_Email_Automation/AI-powered%20email%20processing%20autoresponder%20and%20response%20approval%20%28Yes_No%29.json)

**Related**: [Human in the Loop Email Response System](./Gmail_and_Email_Automation/A%20Very%20Simple%20_Human%20in%20the%20Loop_%20Email%20Response%20System%20Using%20AI%20and%20IMAP.json)

---

### 5. Payment Reconciliation

Bank statement CSV drops into a folder. The workflow parses transactions, matches them against expected payments in your spreadsheet, and flags discrepancies. AI helps with fuzzy matching when names do not match exactly. Exceptions go to a review queue. Matched payments update the ledger.

**Flow**: File Drop --> Parse Transactions --> Match Against Records (AI-assisted) --> Flag Exceptions --> Update Ledger --> Generate Report

**Workflow**: [Reconcile Rent Payments with Local Excel Spreadsheet and OpenAI](./AI_Research_RAG_and_Data_Analysis/Reconcile%20Rent%20Payments%20with%20Local%20Excel%20Spreadsheet%20and%20OpenAI.json)

---

For the full list of enterprise-relevant workflows organized by category (Finance Ops, Consulting Delivery, Enterprise Controls, Sales/CRM), see [docs/ENTERPRISE_SHOWCASE.md](./docs/ENTERPRISE_SHOWCASE.md).

---

## What Else Is Here

The enterprise stuff is the highlight, but there is more. Chatbots, RAG pipelines, social media automation, voice bots - patterns I have collected and organized.

<p align="center">
  <img src="./img/workflow_distribution.svg" alt="Workflow distribution" width="100%">
</p>

### Quick Picks

| Use Case | Workflow |
|----------|----------|
| Basic AI Chat | [AI agent chat](./OpenAI_and_LLMs/AI%20agent%20chat.json) |
| RAG with Vector DB | [RAG Chatbot with Qdrant and OpenAI](./AI_Research_RAG_and_Data_Analysis/Building%20RAG%20Chatbot%20for%20Movie%20Recommendations%20with%20Qdrant%20and%20Open%20AI.json) |
| Telegram Bot | [Telegram AI bot with LangChain](./Telegram/Telegram%20AI%20bot%20with%20LangChain%20nodes.json) |
| PDF Chat | [Chat with PDF (quoting sources)](./PDF_and_Document_Processing/Chat%20with%20PDF%20docs%20using%20AI%20%28quoting%20sources%29.json) |
| Voice Bot | [Voice Chatbot with ElevenLabs](./OpenAI_and_LLMs/AI%20Voice%20Chatbot%20with%20ElevenLabs%20%26%20OpenAI%20for%20Customer%20Service%20and%20Restaurants.json) |
| Deep Research | [Self-hosted Research Agent](./AI_Research_RAG_and_Data_Analysis/Host%20Your%20Own%20AI%20Deep%20Research%20Agent%20with%20n8n%2C%20Apify%20and%20OpenAI%20o3.json) |

Full catalog at [docs/WORKFLOW_CATALOG.md](./docs/WORKFLOW_CATALOG.md).

---

## How I Organize This

<p align="center">
  <img src="./img/architecture.svg" alt="Architecture overview" width="100%">
</p>

| Folder | What is in there |
|--------|------------------|
| `OpenAI_and_LLMs/` | GPT integrations, Ollama, Claude, voice bots, image gen |
| `AI_Research_RAG_and_Data_Analysis/` | Vector DBs, RAG pipelines, research automation |
| `Gmail_and_Email_Automation/` | Auto-labeling, smart replies, email triage |
| `Telegram/` | Bots, voice handling, PDF chat |
| `PDF_and_Document_Processing/` | Extraction, parsing, LlamaParse, Gotenberg |
| `Google_Drive_and_Google_Sheets/` | Spreadsheet automation, Drive management |
| `Slack/` | Bots, alerts, channel management |
| `Other_Integrations_and_Use_Cases/` | LINE, Zoom, weather, IoT, misc |

---

## The AI Agent Pattern

Most LLM workflows follow this structure:

<p align="center">
  <img src="./img/agentic-framework.svg" alt="Agentic framework" width="100%">
</p>

Input comes in (webhook, chat, schedule), hits an LLM with tools attached (HTTP requests, database queries, other workflows), pulls context from memory or vector store, and returns a response. The LangChain agent node in n8n makes this straightforward once you get the hang of it.

---

## Getting Started

```bash
git clone https://github.com/AhmedRaoofuddin/AI_Agents.git
cd AI_Agents
```

Then in n8n: **Workflows > Import from File** and pick a JSON.

**Before you run anything:**

1. Set up credentials for whatever services the workflow uses (OpenAI, Google, etc.)
2. Check for hardcoded values - some workflows have placeholder emails or endpoints
3. Look at the sticky notes in the workflow - I try to document gotchas there

**Common issues:**

- "Credential not found" - create the credential in n8n first
- "Node X is not available" - older n8n version, or missing community node
- LangChain nodes need n8n 1.19+

---

## Tech Stack

**LLMs:** OpenAI (GPT-4, GPT-4o, Whisper, DALL-E), Claude, Gemini, Ollama, Mistral, DeepSeek

**Vector DBs:** Qdrant, Pinecone, Supabase pgvector

**Databases:** Postgres, MongoDB, Redis, Supabase

**Messaging:** Telegram, WhatsApp, Slack, Discord, Gmail, Outlook

**Other:** Google Workspace, Airtable, Notion, HubSpot, Linear, ERPNext

---

## Contributing

If you have a workflow worth sharing:

1. Fork this repo
2. Add your JSON to the right folder
3. Remove any real credentials or API keys (use placeholders)
4. Open a PR

I am not strict about format. If it works and it is useful, I will probably merge it.

---

## License

Free to use for learning and reference. If you want to use these commercially, reach out first.

---

Maintained by **Ahmed Raoofuddin** - [github.com/AhmedRaoofuddin](https://github.com/AhmedRaoofuddin)
