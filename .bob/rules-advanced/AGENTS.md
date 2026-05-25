# Advanced Mode Rules - AI Onboarding Assistant

## Critical Advanced Coding Constraints (Non-Obvious Only)

### Agent Response Grounding
- HR and IT agents MUST return "I don't have that information, please contact [HR/IT] directly" when ICA Context Studio has no answer
- Never allow agents to use general LLM knowledge - all answers must be grounded in enterprise knowledge graph
- MCP queries to ICA Context Studio are mandatory, not optional

### Safety Layer Integration
- Azure Content Safety screening happens BEFORE message reaches ICA Workflow
- Backend must reject any message that fails safety screening - do not pass to agents
- Safety check is synchronous - no async bypass allowed

### SSE Streaming Implementation
- All agent responses must stream via Server-Sent Events (SSE)
- Frontend expects word-by-word streaming, not batch responses
- Connection must remain open until complete response delivered

### Database Schema Requirements
- Checklist Agent queries require specific 90-day milestone structure: Day 1, 7, 30, 60, 90
- Booking Agent expects calendar table with availability slots, not external calendar API
- Task status must be one of: pending, in_progress, completed

### ICA Workflow Routing
- Supervisor node must analyze message intent before routing
- Single message can route to multiple agents in parallel if needed
- Agent responses must include citations from ICA Context Studio

### MCP Integration
- Use MCP protocol for all ICA Context Studio queries
- MCP servers must be configured for HR knowledge, IT knowledge, and onboarding ontology
- Browser tools available for external research if needed

### React 19 + TypeScript
- Use React 19 features (no legacy patterns)
- Strict TypeScript - no `any` types
- Tailwind CSS v4 syntax only

### FastAPI Backend
- Python 3.12 required
- All endpoints must handle SSE streaming
- Authentication middleware required on all routes
- Error responses must not expose internal architecture
