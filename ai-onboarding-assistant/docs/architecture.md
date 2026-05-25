# AI Onboarding Assistant - Architecture Documentation

## Table of Contents
1. [System Overview](#system-overview)
2. [Architecture Diagram](#architecture-diagram)
3. [Component Details](#component-details)
4. [Data Flow](#data-flow)
5. [Technology Stack](#technology-stack)
6. [Integration Points](#integration-points)
7. [Security Architecture](#security-architecture)
8. [Deployment Architecture](#deployment-architecture)

---

## System Overview

The AI Onboarding Assistant is an enterprise-grade application designed to streamline the employee onboarding process through intelligent AI agents. Built for IBM BOB-A-Thon 2026, it provides instant answers to HR and IT questions, tracks 90-day milestones, and facilitates meeting scheduling.

### Key Objectives
- **Reduce onboarding time** by 40% through instant AI-powered answers
- **Improve employee experience** with 24/7 availability
- **Decrease HR/IT workload** by automating repetitive queries
- **Track progress** with structured 90-day checklists

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           USER INTERFACE LAYER                           │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    React 19 Frontend (SPA)                       │   │
│  │                                                                   │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │   │
│  │  │   Chat   │  │ Calendar │  │ Activity │  │   Auth   │       │   │
│  │  │   Tab    │  │   Tab    │  │   Tab    │  │  Modal   │       │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │   │
│  │                                                                   │   │
│  │  Components: ChatInput, MessageList, ChecklistItem, SlotPicker  │   │
│  │  Hooks: useChat, useSSE, useAuth                                │   │
│  │  State: Zustand (global state management)                       │   │
│  │  Styling: Tailwind CSS v4                                       │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                           │
│                              ↕ HTTP/SSE                                  │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                          API GATEWAY LAYER                               │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    FastAPI Backend (Python 3.13)                 │   │
│  │                                                                   │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │   │
│  │  │ Auth Routes  │  │ Chat Routes  │  │Calendar/Task │         │   │
│  │  │              │  │              │  │   Routes     │         │   │
│  │  │ /auth/login  │  │/chat/stream  │  │/calendar/*   │         │   │
│  │  │ /auth/me     │  │/chat/history │  │/checklist/*  │         │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘         │   │
│  │                                                                   │   │
│  │  Middleware: CORS, Authentication (JWT), Error Handling         │   │
│  │  SSE Streaming: Real-time response delivery                     │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                           │
│                              ↕ Internal APIs                             │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         BUSINESS LOGIC LAYER                             │
│                                                                           │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐     │
│  │ Safety Service   │  │ ICA Workflow     │  │ Session Service  │     │
│  │                  │  │ Service          │  │                  │     │
│  │ • Content        │  │ • Agent routing  │  │ • JWT tokens     │     │
│  │   screening      │  │ • Message        │  │ • Password hash  │     │
│  │ • Keyword filter │  │   orchestration  │  │ • Auth logic     │     │
│  │ • Azure ready    │  │ • Demo responses │  │                  │     │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘     │
│                                                                           │
│                              ↕ External APIs                             │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         AI ORCHESTRATION LAYER                           │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    ICA Workflow API (IBM)                        │   │
│  │                                                                   │   │
│  │  ┌──────────────────────────────────────────────────────────┐  │   │
│  │  │              Supervisor Node (Routing Logic)              │  │   │
│  │  │  • Analyzes user intent                                   │  │   │
│  │  │  • Routes to appropriate agent(s)                         │  │   │
│  │  │  • Handles parallel agent execution                       │  │   │
│  │  └──────────────────────────────────────────────────────────┘  │   │
│  │                                                                   │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │   │
│  │  │    HR    │  │    IT    │  │Checklist │  │ Booking  │      │   │
│  │  │  Agent   │  │  Agent   │  │  Agent   │  │  Agent   │      │   │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │   │
│  │       ↓              ↓              ↓              ↓            │   │
│  └───────┼──────────────┼──────────────┼──────────────┼───────────┘   │
│          │              │              │              │                 │
│          └──────────────┴──────────────┴──────────────┘                │
│                              ↓ MCP Protocol                             │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         KNOWLEDGE LAYER                                  │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │              ICA Context Studio (IBM Knowledge Graph)            │   │
│  │                                                                   │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │   │
│  │  │ HR Policies  │  │  IT Guides   │  │  Onboarding  │         │   │
│  │  │              │  │              │  │   Ontology   │         │   │
│  │  │ • Leave      │  │ • Setup      │  │ • Milestones │         │   │
│  │  │ • Benefits   │  │ • VPN        │  │ • Tasks      │         │   │
│  │  │ • Compliance │  │ • Software   │  │ • Timeline   │         │   │
│  │  └──────────────┘  └──────────────┘  └──────────────┘         │   │
│  │                                                                   │   │
│  │  Access: Model Context Protocol (MCP)                           │   │
│  │  Features: Semantic search, citations, version control          │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         DATA PERSISTENCE LAYER                           │
│                                                                           │
│  ┌──────────────────────────────────────────────────────────────┐      │
│  │              SQLite (Dev) / PostgreSQL (Prod)                 │      │
│  │                                                                │      │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │      │
│  │  │  Users   │  │ Sessions │  │ Messages │  │  Tasks   │    │      │
│  │  │          │  │          │  │          │  │          │    │      │
│  │  │ • id     │  │ • token  │  │ • role   │  │ • status │    │      │
│  │  │ • email  │  │ • expiry │  │ • content│  │ • due    │    │      │
│  │  │ • role   │  │ • user_id│  │ • agent  │  │ • user   │    │      │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │      │
│  │                                                                │      │
│  │  ORM: SQLAlchemy                                              │      │
│  │  Migrations: Alembic (production)                             │      │
│  └──────────────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────┐
│                         SECURITY LAYER                                   │
│                                                                           │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │              Azure Content Safety (Microsoft)                    │   │
│  │                                                                   │   │
│  │  • Pre-screens all user messages                                │   │
│  │  • Blocks hate speech, violence, self-harm, sexual content      │   │
│  │  • Severity thresholds: 0-2 (safe), 3-6 (unsafe)               │   │
│  │  • Fail-closed in production, fail-open in demo                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. Frontend Layer (React 19)

#### Chat Tab
- **Purpose**: Real-time AI conversation interface
- **Components**:
  - `ChatInput`: Message input with send button
  - `MessageList`: Scrollable message history with user/assistant bubbles
  - SSE connection for streaming responses
- **State Management**: Zustand for messages, loading states
- **Features**: Word-by-word streaming, auto-scroll, message persistence

#### Calendar Tab
- **Purpose**: Meeting scheduling interface
- **Components**:
  - `SlotPicker`: Available time slot selection
  - Meeting type selector (orientation, 1-on-1, training)
- **Integration**: Backend calendar API
- **Features**: Conflict detection, confirmation emails

#### Activity Tab
- **Purpose**: 90-day onboarding progress tracking
- **Components**:
  - `ChecklistItem`: Individual task with status (pending/in-progress/completed)
  - Milestone grouping (Day 1, 7, 30, 60, 90)
- **Features**: Progress bar, task completion tracking

### 2. Backend Layer (FastAPI)

#### Authentication Routes (`/auth`)
- `POST /auth/register`: Create new user account
- `POST /auth/login`: JWT token generation
- `GET /auth/me`: Get current user profile
- **Security**: bcrypt password hashing, JWT with expiry

#### Chat Routes (`/chat`)
- `POST /chat/stream`: SSE streaming endpoint
  - Accepts user message
  - Screens with Azure Content Safety
  - Routes to ICA Workflow
  - Streams response word-by-word
- `GET /chat/history`: Retrieve message history
- **Features**: Real-time streaming, message persistence

#### Calendar Routes (`/calendar`)
- `GET /calendar/slots`: Available meeting slots
- `POST /calendar/book`: Create booking
- `GET /calendar/bookings`: User's bookings
- **Features**: Conflict detection, email notifications

#### Checklist Routes (`/checklist`)
- `GET /checklist/tasks`: Get 90-day tasks
- `PUT /checklist/tasks/:id`: Update task status
- `GET /checklist/progress`: Overall progress percentage

### 3. Service Layer

#### Safety Service
```python
class SafetyService:
    - screen_message(text: str) -> (bool, str)
    - Demo mode: Keyword-based filtering
    - Production: Azure Content Safety API
    - Blocks: hack, exploit, attack, malware, virus
```

#### ICA Workflow Service
```python
class ICAWorkflowService:
    - send_message(user_id, message) -> AsyncGenerator
    - Demo mode: Intelligent agent routing
    - Production: ICA Workflow API integration
    - Agents: HR, IT, Checklist, Booking
```

#### Session Service
```python
class SessionService:
    - create_access_token(data: dict) -> str
    - verify_token(token: str) -> dict
    - authenticate_user(email, password) -> User
    - get_password_hash(password: str) -> str
```

### 4. AI Agent Layer

#### HR Agent
- **Expertise**: HR policies, benefits, leave, compliance
- **Knowledge Source**: ICA Context Studio (HR policies)
- **Grounding Rule**: ONLY answer from enterprise knowledge
- **Response Format**: Structured with citations

#### IT Agent
- **Expertise**: Laptop setup, VPN, software access, passwords
- **Knowledge Source**: ICA Context Studio (IT guides)
- **Grounding Rule**: Never improvise IT instructions
- **Response Format**: Step-by-step guides with links

#### Checklist Agent
- **Expertise**: 90-day onboarding tasks and milestones
- **Data Source**: PostgreSQL database
- **Functionality**: Show tasks, update status, track progress
- **Response Format**: Structured checklist with due dates

#### Booking Agent
- **Expertise**: Meeting scheduling and calendar management
- **Data Source**: PostgreSQL database
- **Functionality**: Show slots, create bookings, send confirmations
- **Response Format**: Available slots with booking links

---

## Data Flow

### User Message Flow (Chat)

```
1. User types message in ChatInput
   ↓
2. Frontend sends POST to /api/v1/chat/stream
   ↓
3. Backend: Safety Service screens message
   ↓ (if safe)
4. Backend: Save user message to database
   ↓
5. Backend: Send to ICA Workflow Service
   ↓
6. ICA Workflow: Supervisor analyzes intent
   ↓
7. ICA Workflow: Routes to appropriate agent(s)
   ↓
8. Agent: Queries ICA Context Studio via MCP
   ↓
9. Agent: Generates grounded response with citations
   ↓
10. Backend: Streams response via SSE (word-by-word)
    ↓
11. Frontend: Displays streaming response in MessageList
    ↓
12. Backend: Saves assistant message to database
```

### Authentication Flow

```
1. User enters email/password in login form
   ↓
2. Frontend sends POST to /api/v1/auth/login
   ↓
3. Backend: Session Service verifies credentials
   ↓
4. Backend: Generates JWT token (24h expiry)
   ↓
5. Backend: Creates session record in database
   ↓
6. Frontend: Stores token in localStorage
   ↓
7. Frontend: Adds token to all subsequent requests (Authorization header)
   ↓
8. Backend: Validates token on each request
```

### Task Update Flow

```
1. User clicks checkbox in Activity tab
   ↓
2. Frontend sends PUT to /api/v1/checklist/tasks/:id
   ↓
3. Backend: Validates user owns task
   ↓
4. Backend: Updates task status in database
   ↓
5. Backend: Recalculates progress percentage
   ↓
6. Frontend: Updates UI with new status
   ↓
7. Frontend: Shows progress bar update
```

---

## Technology Stack

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| React | 19.0.0 | UI framework |
| TypeScript | 5.6.0 | Type safety |
| Tailwind CSS | 4.0.0 | Styling |
| Vite | 6.0.0 | Build tool |
| Axios | 1.7.0 | HTTP client |
| Zustand | 5.0.0 | State management |

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| FastAPI | 0.115.5 | Web framework |
| Python | 3.13 | Language |
| SQLAlchemy | 2.0.36 | ORM |
| Pydantic | 2.10.3 | Data validation |
| python-jose | 3.3.0 | JWT handling |
| passlib | 1.7.4 | Password hashing |
| httpx | 0.28.1 | Async HTTP |
| sse-starlette | 2.2.1 | SSE streaming |

### AI & Integration
| Service | Purpose |
|---------|---------|
| ICA Workflow API | Agent orchestration |
| ICA Context Studio | Knowledge graph |
| Azure Content Safety | Message screening |
| MCP | Knowledge access protocol |

### Database
| Technology | Environment | Purpose |
|------------|-------------|---------|
| SQLite | Development | Local database |
| PostgreSQL | Production | Scalable database |

---

## Integration Points

### 1. ICA Workflow API
- **Endpoint**: `https://ica-workflow.ibm.com/api/v1`
- **Authentication**: Bearer token
- **Protocol**: REST + SSE
- **Purpose**: Agent orchestration and routing
- **Request Format**:
```json
{
  "user_id": 123,
  "message": "What's the leave policy?",
  "stream": true
}
```
- **Response Format**: SSE stream with JSON chunks

### 2. ICA Context Studio (MCP)
- **Protocol**: Model Context Protocol
- **Purpose**: Enterprise knowledge access
- **Features**:
  - Semantic search
  - Citation tracking
  - Version control
  - Access control
- **Query Example**:
```python
context = mcp.query(
    query="leave policy for new employees",
    sources=["hr-policies"],
    max_results=5
)
```

### 3. Azure Content Safety
- **Endpoint**: `https://<resource>.cognitiveservices.azure.com`
- **Authentication**: API key
- **Purpose**: Content moderation
- **Categories**: Hate, self-harm, sexual, violence
- **Severity Levels**: 0-6 (threshold: 3)

---

## Security Architecture

### Authentication & Authorization
- **Method**: JWT (JSON Web Tokens)
- **Token Expiry**: 24 hours
- **Storage**: localStorage (frontend), database (backend)
- **Password**: bcrypt hashing with salt
- **Session Management**: Database-backed sessions

### Content Security
- **Pre-screening**: Azure Content Safety on all messages
- **Fail-closed**: Reject unsafe content in production
- **Fail-open**: Allow in demo mode with logging
- **Audit Trail**: All messages logged with safety status

### API Security
- **CORS**: Configured for frontend origin only
- **Rate Limiting**: 100 requests/minute per user
- **Input Validation**: Pydantic models for all inputs
- **SQL Injection**: SQLAlchemy ORM prevents injection
- **XSS Protection**: React auto-escapes content

### Data Privacy
- **Encryption**: HTTPS/TLS for all communications
- **PII Handling**: Minimal collection, encrypted at rest
- **Access Control**: Role-based (employee, manager, admin)
- **Audit Logs**: All data access logged

---

## Deployment Architecture

### Development Environment
```
Local Machine
├── Frontend: http://localhost:5173 (Vite dev server)
├── Backend: http://localhost:8000 (Uvicorn)
└── Database: SQLite (./backend/onboarding.db)
```

### Production Environment (Recommended)
```
Cloud Infrastructure (IBM Cloud / AWS / Azure)
│
├── Load Balancer (HTTPS)
│   ├── Frontend: Static hosting (S3/Cloud Storage)
│   │   └── CDN: CloudFront/Akamai
│   │
│   └── Backend: Container orchestration (Kubernetes)
│       ├── API Pods (3+ replicas)
│       ├── Worker Pods (for async tasks)
│       └── Auto-scaling based on load
│
├── Database: PostgreSQL (managed service)
│   ├── Primary (read/write)
│   ├── Replica (read-only)
│   └── Automated backups
│
├── Cache: Redis (session storage, rate limiting)
│
├── Message Queue: RabbitMQ (async processing)
│
└── Monitoring
    ├── Application: Prometheus + Grafana
    ├── Logs: ELK Stack (Elasticsearch, Logstash, Kibana)
    └── Alerts: PagerDuty
```

### Scaling Strategy
- **Horizontal Scaling**: Add more API pods
- **Database**: Read replicas for queries
- **Caching**: Redis for frequent queries
- **CDN**: Static assets cached globally
- **Load Balancing**: Round-robin with health checks

---

## Performance Considerations

### Frontend Optimization
- **Code Splitting**: Lazy load components
- **Bundle Size**: < 500KB gzipped
- **Caching**: Service worker for offline support
- **Images**: WebP format, lazy loading

### Backend Optimization
- **Connection Pooling**: SQLAlchemy pool (10-20 connections)
- **Async I/O**: FastAPI async endpoints
- **Caching**: Redis for frequent queries (5-minute TTL)
- **Database Indexing**: On user_id, created_at, email

### SSE Streaming
- **Chunk Size**: 50-100 characters per chunk
- **Delay**: 50ms between chunks (realistic typing)
- **Timeout**: 60 seconds max
- **Reconnection**: Automatic with exponential backoff

---

## Monitoring & Observability

### Metrics to Track
- **Response Time**: P50, P95, P99 latencies
- **Error Rate**: 4xx, 5xx errors per endpoint
- **Throughput**: Requests per second
- **Database**: Query time, connection pool usage
- **SSE**: Active connections, stream duration

### Logging
- **Structured Logs**: JSON format
- **Log Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Correlation IDs**: Track requests across services
- **Sensitive Data**: Redact passwords, tokens, PII

### Alerts
- **Critical**: API down, database unreachable
- **Warning**: High error rate (>5%), slow responses (>2s)
- **Info**: Deployment completed, scaling event

---

## Future Enhancements

1. **Voice Interface**: Speech-to-text for chat input
2. **Mobile App**: React Native version
3. **Analytics Dashboard**: Manager view of team progress
4. **Multilingual Support**: i18n for global teams
5. **Advanced Analytics**: ML-powered insights
6. **Integration**: Slack, Teams, email notifications
7. **Gamification**: Badges, leaderboards for task completion
8. **Video Onboarding**: Embedded training videos

---

**Document Version**: 1.0
**Last Updated**: 2026-05-24
**Author**: AI Onboarding Assistant Team
**For**: IBM BOB-A-Thon 2026
