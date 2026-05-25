# Plan Mode Rules - AI Onboarding Assistant

## Architectural Constraints (Non-Obvious Only)

### Mandatory Sequential Flow
- Every user message MUST pass through Azure Content Safety BEFORE reaching ICA Workflow
- No bypass or parallel path allowed - safety is a blocking gate, not async check
- Failed safety check terminates request immediately (no fallback to agents)

### Agent Coupling and Dependencies
- ICA Workflow Supervisor has hidden dependency on message intent classification
- HR/IT agents are tightly coupled to ICA Context Studio - cannot function without MCP connection
- Checklist/Booking agents are tightly coupled to PostgreSQL schema - schema changes break agents
- All four agents expect specific response format from ICA Context Studio (not documented in API)

### Knowledge Graph Constraints
- ICA Context Studio knowledge graph is read-only for HR/IT agents (no write operations)
- Knowledge updates must happen outside agent runtime (not via agent actions)
- MCP protocol requires specific authentication tokens (not standard OAuth)

### Streaming Architecture Limitations
- SSE streaming requires persistent connection - cannot use request/response pattern
- Frontend must handle connection drops and reconnection logic
- Partial responses cannot be cached (streaming is stateful)

### Database Schema Rigidity
- 90-day milestone structure is hardcoded in Checklist Agent logic (Day 1/7/30/60/90)
- Changing milestone days requires agent logic updates, not just database changes
- Task status enum is enforced at agent level, not database level (pending/in_progress/completed)

### ICA Workflow Routing Logic
- Supervisor node uses undocumented intent classification model
- Multi-agent routing happens in parallel, not sequential (can cause race conditions)
- Agent responses must be merged by Supervisor before returning to backend

### Performance Bottlenecks
- MCP queries to ICA Context Studio are synchronous (blocking)
- Each agent query adds latency to response time
- No caching layer between agents and ICA Context Studio (every query hits knowledge graph)

### Security Boundaries
- Azure Content Safety is the only security layer before LLM processing
- No additional input validation in ICA Workflow (assumes safety check is sufficient)
- Agent responses are not re-screened (assumes grounded responses are safe)

### Scalability Constraints
- PostgreSQL is single instance (no replication for demo)
- ICA Context Studio has query rate limits (not documented)
- SSE connections consume server resources (connection pooling required)

### Technology Lock-in
- ICA Platform is proprietary (cannot swap for open-source alternatives)
- MCP protocol is ICA-specific (not standard like OpenAPI)
- Azure Content Safety cannot be replaced without architecture changes