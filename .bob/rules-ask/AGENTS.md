# Ask Mode Rules - AI Onboarding Assistant

## Documentation Context (Non-Obvious Only)

### Architecture Flow Understanding
- Message flow is strictly sequential: Frontend → Backend → Azure Safety → ICA Workflow → Agent → ICA Context Studio → Response
- Safety screening is NOT optional - it's a mandatory gate before any AI processing
- ICA Workflow Supervisor is the routing brain - it decides which agent(s) handle each message

### Agent Specialization
- HR Agent and IT Agent are knowledge-only agents - they query but never create/update data
- Checklist Agent and Booking Agent are action agents - they read AND write to PostgreSQL
- All four agents connect to ICA Context Studio via MCP, but only HR/IT query knowledge graphs

### Knowledge Grounding Rules
- "Grounded response" means answer MUST come from ICA Context Studio, not LLM training data
- Citations are mandatory - every answer must reference source document from knowledge base
- If ICA Context Studio has no answer, agents must explicitly say so (no hallucination allowed)

### 90-Day Onboarding Structure
- Day 1: Badge, orientation, meet manager, IT setup
- Day 7: Compliance training, benefits enrollment
- Day 30: Role training, meet stakeholders
- Day 60: First performance check-in, project assignment
- Day 90: 90-day review meeting, full independence

### SSE Streaming Behavior
- Responses appear word-by-word in real-time (not batch delivery)
- Connection stays open until complete response delivered
- Frontend must handle partial responses gracefully

### ICA Context Studio Organization
- Contains three knowledge domains: HR policies, IT guides, onboarding ontology
- Accessed exclusively via MCP protocol (not REST API)
- Knowledge graph structure enables semantic search and relationship queries

### Technology Choices Rationale
- React 19: Latest features for better streaming UX
- FastAPI: Native async support for SSE streaming
- PostgreSQL: Relational data for tasks and calendar (not NoSQL)
- Azure Content Safety: Enterprise-grade safety screening
- ICA Platform: Unified AI orchestration and knowledge management