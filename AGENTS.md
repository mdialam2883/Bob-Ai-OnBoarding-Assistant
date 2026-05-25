# AGENTS.md

This file provides guidance to agents when working with code in this repository.

## Project: Enterprise AI Onboarding Assistant
**IBM BOB-A-Thon 2026**

Enterprise AI assistant helping new employees navigate their first 90 days at the company with instant answers about HR policies, IT setup, onboarding tasks, and meeting scheduling.

## Technology Stack

**Frontend**: React 19 + TypeScript + Tailwind CSS v4
- Three tabs: Chat | Calendar | Activity
- SSE streaming for real-time chat responses
- Speech-to-text support

**Backend**: FastAPI + Python 3.12
- SSE streaming endpoints
- Session management
- Authentication middleware

**AI Orchestration**: ICA Workflow API
- Routes messages to specialized agents
- Supervisor node for intelligent routing
- Parallel agent execution support

**AI Agents**: ICA Agentic App Studio (4 specialized agents)
- HR Agent: HR policy questions
- IT Agent: IT setup guidance
- Checklist Agent: 90-day task management
- Booking Agent: Calendar scheduling

**Knowledge Layer**: ICA Context Studio
- Enterprise knowledge graph
- HR policies, IT guides, onboarding ontology
- Accessed via MCP (Model Context Protocol)

**Safety**: Azure Content Safety
- Pre-screens all user messages
- Blocks unsafe content before LLM processing

**Database**: PostgreSQL
- User sessions and authentication
- 90-day onboarding tasks
- Calendar bookings
- Progress tracking

## Critical Architecture Flow

```
User Message
    ↓
React Frontend (SSE connection)
    ↓
FastAPI Backend
    ↓
Azure Content Safety (mandatory screening)
    ↓
ICA Workflow API (supervisor routing)
    ↓
Specialized Agent (HR/IT/Checklist/Booking)
    ↓
ICA Context Studio via MCP (knowledge queries)
    ↓
Grounded Response (with citations)
    ↓
SSE Stream back to Frontend
```

## Four Specialized Agents

### 1. HR Agent
**Purpose**: Answer HR policy questions
**Knowledge Source**: ICA Context Studio (HR policies)
**Critical Rule**: ONLY answer from enterprise knowledge. If not found, respond: "I don't have that information, please contact HR directly"
**Examples**: Leave policies, benefits, compliance training, code of conduct

### 2. IT Agent
**Purpose**: Answer IT setup and access questions
**Knowledge Source**: ICA Context Studio (IT guides)
**Critical Rule**: ONLY answer from enterprise knowledge. Never improvise IT instructions
**Examples**: Laptop setup, VPN config, software access, email setup

### 3. Checklist Agent
**Purpose**: Manage 90-day onboarding tasks
**Data Source**: PostgreSQL database
**Functionality**: Show tasks, update completion status, track progress
**Milestones**: Day 1, Day 7, Day 30, Day 60, Day 90

### 4. Booking Agent
**Purpose**: Schedule onboarding meetings
**Data Source**: PostgreSQL database
**Functionality**: Show available slots, create bookings, send confirmations
**Meeting Types**: Orientation, manager check-ins, training sessions

## Non-Negotiable Rules

1. **Grounding Requirement**: HR and IT agents MUST only answer from ICA Context Studio knowledge. No general LLM knowledge allowed.

2. **Safety First**: Azure Content Safety screens EVERY message BEFORE any LLM processing. Failed screening terminates request immediately.

3. **MCP Protocol**: All agent-to-knowledge queries use MCP via ICA Context Studio.

4. **SSE Streaming**: All chat responses stream word-by-word to frontend. No batch responses.

5. **Citations Required**: Every HR/IT answer must include source document citation from ICA Context Studio.

6. **No External APIs**: Booking agent uses PostgreSQL only (no external calendar APIs for demo scope).

## Directory Structure

```
Bob-Ai-OnBoarding-Assistant/
├── AGENTS.md                    # This file
├── .bob/
│   ├── rules-code/AGENTS.md    # Code mode specific rules
│   ├── rules-advanced/AGENTS.md # Advanced mode rules
│   ├── rules-ask/AGENTS.md     # Ask mode documentation context
│   └── rules-plan/AGENTS.md    # Plan mode architecture constraints
└── ai-onboarding-assistant/
    ├── backend/                 # FastAPI application
    ├── frontend/                # React 19 application
    ├── ica-schemas/             # ICA Workflow and agent schemas
    └── docs/                    # Architecture documentation
```

## Development Commands

*To be added once package.json and requirements.txt are created*

## Business Value

**Problem Solved**: New employees feel lost during onboarding, HR/IT teams waste time on repetitive questions, important tasks get missed.

**Solution**: Intelligent AI assistant provides instant answers, tracks progress, and schedules meetings - all in one place.

**Target Users**: 
- Primary: New employees (first 90 days)
- Secondary: HR managers, IT support, onboarding managers

## Key Integration Points

- **ICA Context Studio**: Enterprise knowledge brain (HR policies, IT guides, task definitions)
- **ICA Workflow API**: Intelligent message routing and agent orchestration
- **Azure Content Safety**: Mandatory safety gate before AI processing
- **PostgreSQL**: Persistent storage for users, tasks, bookings, progress
- **MCP**: Protocol for agent-to-knowledge communication
