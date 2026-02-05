# Enterprise Showcase

Workflows useful for finance, consulting, and enterprise operations. These are patterns I have found helpful in professional contexts - invoice processing, meeting automation, support ticketing, lead management. Not all are production-ready, but they show what is possible.

---

## Finance Ops

Workflows for invoice processing, payment reconciliation, financial reporting, and expense tracking.

<table>
<tr>
<th>Area</th>
<th>Workflow</th>
<th>Trigger</th>
<th>Systems</th>
<th>Notes</th>
</tr>
<tr>
<td>Invoice Processing</td>
<td><a href="../PDF_and_Document_Processing/Invoice%20data%20extraction%20with%20LlamaParse%20and%20OpenAI.json">Invoice extraction with LlamaParse</a></td>
<td>Webhook</td>
<td>LlamaParse, OpenAI</td>
<td>Extracts structured data (line items, totals, VAT) from PDF invoices</td>
</tr>
<tr>
<td>Payment Reconciliation</td>
<td><a href="../AI_Research_RAG_and_Data_Analysis/Reconcile%20Rent%20Payments%20with%20Local%20Excel%20Spreadsheet%20and%20OpenAI.json">Rent payment reconciliation</a></td>
<td>File watch</td>
<td>Excel, OpenAI</td>
<td>Matches bank statement entries to tenant records using AI</td>
</tr>
<tr>
<td>Expense Tracking</td>
<td><a href="../Gmail_and_Email_Automation/Extract%20spending%20history%20from%20gmail%20to%20google%20sheet.json">Extract spending from Gmail</a></td>
<td>Gmail</td>
<td>Gmail, Google Sheets</td>
<td>Parses receipts and transaction emails into a spreadsheet</td>
</tr>
<tr>
<td>Bank Statements</td>
<td><a href="../PDF_and_Document_Processing/Transcribing%20Bank%20Statements%20To%20Markdown%20Using%20Gemini%20Vision%20AI.json">Bank statement transcription</a></td>
<td>Manual</td>
<td>Gemini Vision</td>
<td>OCR for bank statements using vision AI</td>
</tr>
<tr>
<td>Stock Analysis</td>
<td><a href="../OpenAI_and_LLMs/AI-Powered%20RAG%20Workflow%20For%20Stock%20Earnings%20Report%20Analysis.json">Earnings report analysis (RAG)</a></td>
<td>Chat</td>
<td>Pinecone, OpenAI, Gemini</td>
<td>Q&A over earnings reports using vector search</td>
</tr>
<tr>
<td>Stock Analysis</td>
<td><a href="../OpenAI_and_LLMs/AI%20Crew%20to%20Automate%20Fundamental%20Stock%20Analysis%20-%20Q%26A%20Workflow.json">Fundamental stock analysis</a></td>
<td>Chat</td>
<td>OpenAI</td>
<td>Multi-agent workflow for analyzing company fundamentals</td>
</tr>
<tr>
<td>Market News</td>
<td><a href="../Gmail_and_Email_Automation/%F0%9F%93%88%20Receive%20Daily%20Market%20News%20from%20FT.com%20to%20your%20Microsoft%20outlook%20inbox.json">Daily FT market news</a></td>
<td>Schedule</td>
<td>FT.com, Outlook</td>
<td>Scheduled scrape and email of market headlines</td>
</tr>
<tr>
<td>Analytics Reporting</td>
<td><a href="../AI_Research_RAG_and_Data_Analysis/Create%20a%20Google%20Analytics%20Data%20Report%20with%20AI%20and%20sent%20it%20to%20E-Mail%20and%20Telegram.json">Google Analytics AI report</a></td>
<td>Schedule</td>
<td>Google Analytics, OpenAI, Email, Telegram</td>
<td>Generates AI summary of analytics data</td>
</tr>
</table>

---

## Consulting Delivery

Workflows for meetings, project management, proposals, and client communication.

<table>
<tr>
<th>Area</th>
<th>Workflow</th>
<th>Trigger</th>
<th>Systems</th>
<th>Notes</th>
</tr>
<tr>
<td>Meeting Follow-up</td>
<td><a href="../OpenAI_and_LLMs/Actioning%20Your%20Meeting%20Next%20Steps%20using%20Transcripts%20and%20AI.json">Meeting next steps from transcripts</a></td>
<td>Calendar event</td>
<td>Google Meet, OpenAI</td>
<td>Extracts action items from meeting transcripts</td>
</tr>
<tr>
<td>Meeting Summary</td>
<td><a href="../OpenAI_and_LLMs/Daily%20meetings%20summarization%20with%20Gemini%20AI.json">Daily meeting summaries</a></td>
<td>Schedule</td>
<td>Gemini</td>
<td>Batch summarization of the day's meetings</td>
</tr>
<tr>
<td>Meeting Assistant</td>
<td><a href="../Other_Integrations_and_Use_Cases/Zoom%20AI%20Meeting%20Assistant%20creates%20mail%20summary%2C%20ClickUp%20tasks%20and%20follow-up%20call.json">Zoom meeting assistant</a></td>
<td>Manual</td>
<td>Zoom, ClickUp, Email</td>
<td>Creates tasks and follow-up emails from Zoom recordings</td>
</tr>
<tr>
<td>Meeting Insights</td>
<td><a href="../OpenAI_and_LLMs/AI%20Agent%20for%20realtime%20insights%20on%20meetings.json">Realtime meeting insights</a></td>
<td>Webhook</td>
<td>OpenAI</td>
<td>Live analysis during meetings</td>
</tr>
<tr>
<td>Scheduling</td>
<td><a href="../OpenAI_and_LLMs/Suggest%20meeting%20slots%20using%20AI.json">AI meeting slot suggestions</a></td>
<td>Chat</td>
<td>Calendar, OpenAI</td>
<td>Finds optimal meeting times based on availability</td>
</tr>
<tr>
<td>RFP Automation</td>
<td><a href="../OpenAI_and_LLMs/Automate%20Your%20RFP%20Process%20with%20OpenAI%20Assistants.json">RFP process automation</a></td>
<td>Webhook</td>
<td>PDF, OpenAI Assistants</td>
<td>Parses RFP documents and generates response drafts</td>
</tr>
<tr>
<td>Project Management</td>
<td><a href="../Airtable/AI%20Agent%20for%20project%20management%20and%20meetings%20with%20Airtable%20and%20Fireflies.json">Project management with Fireflies</a></td>
<td>Webhook</td>
<td>Fireflies, Airtable</td>
<td>Syncs meeting notes to project tracking</td>
</tr>
<tr>
<td>Calendar Assistant</td>
<td><a href="../OpenAI_and_LLMs/AI%20Agent%20_%20Google%20calendar%20assistant%20using%20OpenAI.json">Google Calendar AI assistant</a></td>
<td>Chat</td>
<td>Google Calendar, OpenAI</td>
<td>Natural language calendar management</td>
</tr>
<tr>
<td>Competitor Research</td>
<td><a href="../Notion/Automate%20Competitor%20Research%20with%20Exa.ai%2C%20Notion%20and%20AI%20Agents.json">Competitor research automation</a></td>
<td>Manual</td>
<td>Exa.ai, Notion, OpenAI</td>
<td>Gathers and organizes competitor intelligence</td>
</tr>
</table>

---

## Enterprise Controls

Support ticketing, issue management, security operations, and approval workflows.

<table>
<tr>
<th>Area</th>
<th>Workflow</th>
<th>Trigger</th>
<th>Systems</th>
<th>Notes</th>
</tr>
<tr>
<td>Support Ticketing</td>
<td><a href="../Slack/Customer%20Support%20Channel%20and%20Ticketing%20System%20with%20Slack%20and%20Linear.json">Slack to Linear ticketing</a></td>
<td>Slack</td>
<td>Slack, Linear</td>
<td>Creates tickets from Slack messages</td>
</tr>
<tr>
<td>Issue Triage</td>
<td><a href="../Slack/Sentiment%20Analysis%20Tracking%20on%20Support%20Issues%20with%20Linear%20and%20Slack.json">Support sentiment tracking</a></td>
<td>Linear event</td>
<td>Linear, Slack, OpenAI</td>
<td>Monitors ticket sentiment and escalates automatically</td>
</tr>
<tr>
<td>Bug Classification</td>
<td><a href="../Other_Integrations_and_Use_Cases/Classify%20new%20bugs%20in%20Linear%20with%20OpenAI_s%20GPT-4%20and%20move%20them%20to%20the%20right%20team.json">Auto-classify bugs in Linear</a></td>
<td>Linear event</td>
<td>Linear, OpenAI</td>
<td>Routes bugs to correct team based on content</td>
</tr>
<tr>
<td>IT Helpdesk</td>
<td><a href="../Slack/IT%20Ops%20AI%20SlackBot%20Workflow%20-%20Chat%20with%20your%20knowledge%20base.json">IT Ops SlackBot</a></td>
<td>Slack</td>
<td>Slack, Vector DB, OpenAI</td>
<td>RAG-powered IT support bot</td>
</tr>
<tr>
<td>HR Helpdesk</td>
<td><a href="../HR_and_Recruitment/HR%20%26%20IT%20Helpdesk%20Chatbot%20with%20Audio%20Transcription.json">HR helpdesk with voice</a></td>
<td>Chat</td>
<td>Whisper, OpenAI</td>
<td>Handles HR queries via text or voice</td>
</tr>
<tr>
<td>Email Approval</td>
<td><a href="../Gmail_and_Email_Automation/AI-powered%20email%20processing%20autoresponder%20and%20response%20approval%20%28Yes_No%29.json">Email response approval</a></td>
<td>Gmail</td>
<td>Gmail, OpenAI</td>
<td>Human-in-the-loop for AI-drafted replies</td>
</tr>
<tr>
<td>Email Review</td>
<td><a href="../Gmail_and_Email_Automation/A%20Very%20Simple%20_Human%20in%20the%20Loop_%20Email%20Response%20System%20Using%20AI%20and%20IMAP.json">Human-in-the-loop email</a></td>
<td>IMAP</td>
<td>IMAP, OpenAI</td>
<td>Simple approval flow for email responses</td>
</tr>
<tr>
<td>Support Resolution</td>
<td><a href="../OpenAI_and_LLMs/Automate%20Customer%20Support%20Issue%20Resolution%20using%20AI%20Text%20Classifier.json">Support issue classification</a></td>
<td>Webhook</td>
<td>OpenAI</td>
<td>Routes support tickets by category</td>
</tr>
<tr>
<td>Security Ops</td>
<td><a href="../Slack/Enhance%20Security%20Operations%20with%20the%20Qualys%20Slack%20Shortcut%20Bot!.json">Qualys security bot</a></td>
<td>Slack shortcut</td>
<td>Slack, Qualys</td>
<td>Quick vulnerability lookups from Slack</td>
</tr>
<tr>
<td>SIEM Enrichment</td>
<td><a href="../Other_Integrations_and_Use_Cases/Automate%20SIEM%20Alert%20Enrichment%20with%20MITRE%20ATT%26CK%2C%20Qdrant%20%26%20Zendesk%20in%20n8n.json">SIEM alert enrichment</a></td>
<td>Webhook</td>
<td>MITRE ATT&CK, Qdrant, Zendesk</td>
<td>Enriches security alerts with threat intelligence</td>
</tr>
</table>

---

## Sales & CRM

Lead qualification, CRM enrichment, and sales automation.

<table>
<tr>
<th>Area</th>
<th>Workflow</th>
<th>Trigger</th>
<th>Systems</th>
<th>Notes</th>
</tr>
<tr>
<td>Lead Management</td>
<td><a href="../OpenAI_and_LLMs/AI-Driven%20Lead%20Management%20and%20Inquiry%20Automation%20with%20ERPNext%20%26%20n8n.json">Lead management with ERPNext</a></td>
<td>Webhook</td>
<td>ERPNext, OpenAI, Google Sheets</td>
<td>Categorizes and routes new leads automatically</td>
</tr>
<tr>
<td>Lead Qualification</td>
<td><a href="../Google_Drive_and_Google_Sheets/Qualify%20new%20leads%20in%20Google%20Sheets%20via%20OpenAI_s%20GPT-4.json">Lead qualification in Sheets</a></td>
<td>Sheet update</td>
<td>Google Sheets, OpenAI</td>
<td>Scores leads based on form responses</td>
</tr>
<tr>
<td>CRM Enrichment</td>
<td><a href="../Slack/Enrich%20Pipedrive_s%20Organization%20Data%20with%20OpenAI%20GPT-4o%20%26%20Notify%20it%20in%20Slack.json">Pipedrive enrichment</a></td>
<td>Pipedrive</td>
<td>Pipedrive, OpenAI, Slack</td>
<td>Enriches org data and notifies sales team</td>
</tr>
<tr>
<td>Reply Classification</td>
<td><a href="../Other_Integrations_and_Use_Cases/Qualify%20replies%20from%20Pipedrive%20persons%20with%20AI.json">Classify Pipedrive replies</a></td>
<td>Pipedrive</td>
<td>Pipedrive, OpenAI</td>
<td>Identifies interested vs not interested replies</td>
</tr>
<tr>
<td>Sales Research</td>
<td><a href="../OpenAI_and_LLMs/AI%20web%20researcher%20for%20sales.json">AI sales researcher</a></td>
<td>Chat</td>
<td>OpenAI, Web scraping</td>
<td>Researches prospects before outreach</td>
</tr>
<tr>
<td>HubSpot Assistant</td>
<td><a href="../Airtable/vAssistant%20for%20Hubspot%20Chat%20using%20OpenAi%20and%20Airtable.json">HubSpot chat assistant</a></td>
<td>HubSpot</td>
<td>HubSpot, OpenAI, Airtable</td>
<td>AI responses for HubSpot chat widget</td>
</tr>
<tr>
<td>Meeting Prep</td>
<td><a href="../WhatsApp/Automate%20Sales%20Meeting%20Prep%20with%20AI%20%26%20APIFY%20Sent%20To%20WhatsApp.json">Sales meeting prep</a></td>
<td>Manual</td>
<td>Apify, WhatsApp, OpenAI</td>
<td>Gathers prospect intel before calls</td>
</tr>
<tr>
<td>Outreach</td>
<td><a href="../OpenAI_and_LLMs/lemlist%20__%20GPT-3_%20Supercharge%20your%20sales%20workflows.json">lemlist + GPT sales</a></td>
<td>lemlist</td>
<td>lemlist, OpenAI</td>
<td>Personalizes cold outreach sequences</td>
</tr>
<tr>
<td>LinkedIn Outreach</td>
<td><a href="../Notion/Automate%20LinkedIn%20Outreach%20with%20Notion%20and%20OpenAI.json">LinkedIn outreach automation</a></td>
<td>Notion</td>
<td>Notion, OpenAI, LinkedIn</td>
<td>Manages outreach campaigns from Notion</td>
</tr>
</table>

---

## Common Patterns

Looking across these workflows, a few patterns keep showing up:

**Human-in-the-loop** - AI drafts, human approves. Especially for external comms (emails, proposals, support replies). The approval step is usually Slack or email-based.

**Event-driven enrichment** - When a record changes (new lead, new ticket, calendar event), trigger AI analysis and update the record or notify someone. Works well with CRMs and project management tools.

**Scheduled reporting** - Daily/weekly summaries of analytics, meetings, or activity. Usually sends to Slack or email.

**RAG for knowledge** - Vector DB + LLM for internal documentation, policies, product info. IT helpdesk and HR chatbots use this pattern a lot.

**Structured extraction** - PDF or email in, structured JSON out. Invoices, receipts, RFPs, resumes. Almost always uses OpenAI with a defined schema.

---

Back to [README](../README.md) | Full catalog at [WORKFLOW_CATALOG.md](./WORKFLOW_CATALOG.md)
