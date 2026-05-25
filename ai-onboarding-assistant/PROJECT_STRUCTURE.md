# AI Onboarding Assistant - Complete Project Structure

```
ai-onboarding-assistant/
│
├── backend/                                    # FastAPI Python 3.12 Backend
│   ├── app/
│   │   ├── __init__.py                        # App initialization
│   │   ├── main.py                            # FastAPI application entry point
│   │   ├── config.py                          # Configuration settings (env vars, secrets)
│   │   │
│   │   ├── api/                               # API Routes
│   │   │   ├── __init__.py
│   │   │   ├── deps.py                        # Dependency injection (auth, db sessions)
│   │   │   └── v1/                            # API version 1
│   │   │       ├── __init__.py
│   │   │       ├── endpoints/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── chat.py                # SSE streaming chat endpoint
│   │   │       │   ├── auth.py                # Authentication endpoints
│   │   │       │   ├── checklist.py           # 90-day task management endpoints
│   │   │       │   ├── calendar.py            # Booking and calendar endpoints
│   │   │       │   └── health.py              # Health check endpoint
│   │   │       └── router.py                  # API router aggregation
│   │   │
│   │   ├── core/                              # Core functionality
│   │   │   ├── __init__.py
│   │   │   ├── security.py                    # JWT, password hashing, auth middleware
│   │   │   ├── safety.py                      # Azure Content Safety integration
│   │   │   └── sse.py                         # SSE streaming utilities
│   │   │
│   │   ├── services/                          # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── ica_workflow.py                # ICA Workflow API client
│   │   │   ├── ica_context_studio.py          # ICA Context Studio MCP client
│   │   │   ├── agent_orchestrator.py          # Agent routing and response handling
│   │   │   ├── checklist_service.py           # 90-day task management logic
│   │   │   └── booking_service.py             # Calendar booking logic
│   │   │
│   │   ├── models/                            # Database models (SQLAlchemy)
│   │   │   ├── __init__.py
│   │   │   ├── user.py                        # User model
│   │   │   ├── session.py                     # Session model
│   │   │   ├── task.py                        # Onboarding task model
│   │   │   ├── booking.py                     # Calendar booking model
│   │   │   └── message.py                     # Chat message history model
│   │   │
│   │   ├── schemas/                           # Pydantic schemas (request/response)
│   │   │   ├── __init__.py
│   │   │   ├── user.py                        # User schemas
│   │   │   ├── auth.py                        # Auth request/response schemas
│   │   │   ├── chat.py                        # Chat message schemas
│   │   │   ├── task.py                        # Task schemas
│   │   │   └── booking.py                     # Booking schemas
│   │   │
│   │   ├── db/                                # Database configuration
│   │   │   ├── __init__.py
│   │   │   ├── base.py                        # SQLAlchemy base class
│   │   │   ├── session.py                     # Database session management
│   │   │   └── init_db.py                     # Database initialization script
│   │   │
│   │   └── utils/                             # Utility functions
│   │       ├── __init__.py
│   │       ├── logger.py                      # Logging configuration
│   │       └── validators.py                  # Input validation helpers
│   │
│   ├── alembic/                               # Database migrations
│   │   ├── versions/                          # Migration scripts
│   │   ├── env.py                             # Alembic environment config
│   │   └── script.py.mako                     # Migration template
│   │
│   ├── tests/                                 # Backend tests
│   │   ├── __init__.py
│   │   ├── conftest.py                        # Pytest fixtures
│   │   ├── test_api/
│   │   │   ├── test_chat.py
│   │   │   ├── test_auth.py
│   │   │   ├── test_checklist.py
│   │   │   └── test_calendar.py
│   │   └── test_services/
│   │       ├── test_ica_workflow.py
│   │       └── test_safety.py
│   │
│   ├── requirements.txt                       # Python dependencies
│   ├── requirements-dev.txt                   # Development dependencies
│   ├── .env.example                           # Environment variables template
│   ├── alembic.ini                            # Alembic configuration
│   ├── pytest.ini                             # Pytest configuration
│   └── README.md                              # Backend documentation
│
├── frontend/                                  # React 19 + TypeScript Frontend
│   ├── public/
│   │   ├── index.html                         # HTML entry point
│   │   ├── favicon.ico                        # Favicon
│   │   └── assets/                            # Static assets (images, icons)
│   │
│   ├── src/
│   │   ├── main.tsx                           # React 19 entry point
│   │   ├── App.tsx                            # Root component with tab navigation
│   │   ├── vite-env.d.ts                      # Vite TypeScript definitions
│   │   │
│   │   ├── components/                        # Reusable components
│   │   │   ├── layout/
│   │   │   │   ├── Header.tsx                 # App header with user info
│   │   │   │   ├── TabNavigation.tsx          # Three-tab navigation
│   │   │   │   └── Footer.tsx                 # App footer
│   │   │   │
│   │   │   ├── chat/
│   │   │   │   ├── ChatContainer.tsx          # Main chat container
│   │   │   │   ├── MessageList.tsx            # Chat message list
│   │   │   │   ├── MessageBubble.tsx          # Individual message bubble
│   │   │   │   ├── ChatInput.tsx              # Message input with speech-to-text
│   │   │   │   ├── TypingIndicator.tsx        # Streaming typing indicator
│   │   │   │   └── CitationCard.tsx           # Source citation display
│   │   │   │
│   │   │   ├── calendar/
│   │   │   │   ├── CalendarView.tsx           # Calendar grid view
│   │   │   │   ├── TimeSlotPicker.tsx         # Available time slot selector
│   │   │   │   ├── BookingForm.tsx            # Meeting booking form
│   │   │   │   ├── BookingCard.tsx            # Booked meeting card
│   │   │   │   └── BookingConfirmation.tsx    # Booking success modal
│   │   │   │
│   │   │   ├── activity/
│   │   │   │   ├── ActivityDashboard.tsx      # Activity overview
│   │   │   │   ├── ChecklistView.tsx          # 90-day checklist display
│   │   │   │   ├── TaskCard.tsx               # Individual task card
│   │   │   │   ├── MilestoneFilter.tsx        # Day 1/7/30/60/90 filter
│   │   │   │   ├── ProgressBar.tsx            # Overall progress indicator
│   │   │   │   └── TaskStatusBadge.tsx        # Task status badge component
│   │   │   │
│   │   │   └── common/
│   │   │       ├── Button.tsx                 # Reusable button component
│   │   │       ├── Input.tsx                  # Reusable input component
│   │   │       ├── Modal.tsx                  # Reusable modal component
│   │   │       ├── Spinner.tsx                # Loading spinner
│   │   │       └── ErrorBoundary.tsx          # Error boundary wrapper
│   │   │
│   │   ├── pages/                             # Page components (three tabs)
│   │   │   ├── ChatPage.tsx                   # Chat tab page
│   │   │   ├── CalendarPage.tsx               # Calendar tab page
│   │   │   ├── ActivityPage.tsx               # Activity tab page
│   │   │   ├── LoginPage.tsx                  # Login page
│   │   │   └── NotFoundPage.tsx               # 404 page
│   │   │
│   │   ├── hooks/                             # Custom React hooks
│   │   │   ├── useAuth.ts                     # Authentication hook
│   │   │   ├── useSSE.ts                      # SSE streaming hook
│   │   │   ├── useSpeechToText.ts             # Speech recognition hook
│   │   │   ├── useChecklist.ts                # Checklist data hook
│   │   │   └── useBooking.ts                  # Booking data hook
│   │   │
│   │   ├── services/                          # API service clients
│   │   │   ├── api.ts                         # Axios instance configuration
│   │   │   ├── authService.ts                 # Authentication API calls
│   │   │   ├── chatService.ts                 # Chat SSE connection
│   │   │   ├── checklistService.ts            # Checklist API calls
│   │   │   └── bookingService.ts              # Booking API calls
│   │   │
│   │   ├── store/                             # State management (Zustand)
│   │   │   ├── authStore.ts                   # Auth state store
│   │   │   ├── chatStore.ts                   # Chat messages store
│   │   │   ├── checklistStore.ts              # Tasks state store
│   │   │   └── bookingStore.ts                # Bookings state store
│   │   │
│   │   ├── types/                             # TypeScript type definitions
│   │   │   ├── auth.ts                        # Auth types
│   │   │   ├── chat.ts                        # Chat message types
│   │   │   ├── task.ts                        # Task types
│   │   │   ├── booking.ts                     # Booking types
│   │   │   └── api.ts                         # API response types
│   │   │
│   │   ├── utils/                             # Utility functions
│   │   │   ├── formatters.ts                  # Date/time formatters
│   │   │   ├── validators.ts                  # Input validators
│   │   │   └── constants.ts                   # App constants
│   │   │
│   │   └── styles/                            # Global styles
│   │       ├── index.css                      # Tailwind CSS imports
│   │       └── themes.css                     # Theme variables
│   │
│   ├── tests/                                 # Frontend tests
│   │   ├── setup.ts                           # Test setup
│   │   ├── components/
│   │   │   ├── ChatContainer.test.tsx
│   │   │   ├── CalendarView.test.tsx
│   │   │   └── ChecklistView.test.tsx
│   │   └── hooks/
│   │       ├── useSSE.test.ts
│   │       └── useAuth.test.ts
│   │
│   ├── package.json                           # NPM dependencies and scripts
│   ├── tsconfig.json                          # TypeScript configuration
│   ├── vite.config.ts                         # Vite build configuration
│   ├── tailwind.config.js                     # Tailwind CSS v4 configuration
│   ├── .env.example                           # Environment variables template
│   ├── .eslintrc.json                         # ESLint configuration
│   ├── .prettierrc                            # Prettier configuration
│   └── README.md                              # Frontend documentation
│
├── ica-schemas/                               # ICA Platform Schemas
│   ├── workflow/
│   │   ├── supervisor-config.json             # ICA Workflow supervisor configuration
│   │   ├── agent-routing-rules.json           # Message routing rules
│   │   └── workflow-definition.json           # Complete workflow definition
│   │
│   ├── agents/
│   │   ├── hr-agent-config.json               # HR Agent configuration
│   │   ├── it-agent-config.json               # IT Agent configuration
│   │   ├── checklist-agent-config.json        # Checklist Agent configuration
│   │   └── booking-agent-config.json          # Booking Agent configuration
│   │
│   ├── ontology/
│   │   ├── onboarding-ontology.json           # 90-day onboarding ontology
│   │   ├── hr-policies-schema.json            # HR policies knowledge schema
│   │   ├── it-guides-schema.json              # IT setup guides schema
│   │   └── task-definitions.json              # Task milestone definitions
│   │
│   └── mcp/
│       ├── mcp-server-config.json             # MCP server configuration
│       └── context-studio-endpoints.json      # ICA Context Studio API endpoints
│
├── docs/                                      # Documentation
│   ├── architecture/
│   │   ├── system-architecture.md             # Overall system architecture
│   │   ├── data-flow-diagram.md               # Data flow diagrams
│   │   ├── agent-architecture.md              # Agent design and interaction
│   │   └── security-architecture.md           # Security and safety design
│   │
│   ├── api/
│   │   ├── backend-api-spec.md                # FastAPI endpoint documentation
│   │   ├── ica-workflow-integration.md        # ICA Workflow API integration
│   │   └── ica-context-studio-mcp.md          # MCP protocol documentation
│   │
│   ├── deployment/
│   │   ├── local-setup.md                     # Local development setup
│   │   ├── docker-deployment.md               # Docker containerization
│   │   └── production-deployment.md           # Production deployment guide
│   │
│   ├── user-guides/
│   │   ├── employee-user-guide.md             # End-user documentation
│   │   ├── hr-admin-guide.md                  # HR manager guide
│   │   └── it-admin-guide.md                  # IT support guide
│   │
│   └── development/
│       ├── coding-standards.md                # Code style and conventions
│       ├── testing-strategy.md                # Testing approach
│       └── contribution-guide.md              # How to contribute
│
├── .gitignore                                 # Git ignore rules
├── .dockerignore                              # Docker ignore rules
├── docker-compose.yml                         # Docker Compose configuration
├── Dockerfile.backend                         # Backend Docker image
├── Dockerfile.frontend                        # Frontend Docker image
├── README.md                                  # Project overview
└── LICENSE                                    # Project license
```

## Key File Descriptions

### Backend Critical Files

- **app/main.py**: FastAPI app initialization, middleware setup, CORS configuration
- **app/api/v1/endpoints/chat.py**: SSE streaming endpoint for chat, integrates with ICA Workflow
- **app/core/safety.py**: Azure Content Safety client, message screening before LLM
- **app/services/ica_workflow.py**: ICA Workflow API client, supervisor routing logic
- **app/services/ica_context_studio.py**: MCP client for knowledge graph queries
- **app/models/task.py**: 90-day onboarding task model with Day 1/7/30/60/90 milestones

### Frontend Critical Files

- **src/App.tsx**: Root component with three-tab navigation (Chat, Calendar, Activity)
- **src/hooks/useSSE.ts**: Custom hook for SSE streaming connection management
- **src/components/chat/ChatInput.tsx**: Message input with speech-to-text integration
- **src/components/activity/ChecklistView.tsx**: 90-day task checklist with milestone filtering
- **src/components/calendar/TimeSlotPicker.tsx**: Available meeting slot selection
- **src/store/chatStore.ts**: Zustand store for chat messages and streaming state

### ICA Schemas Critical Files

- **ica-schemas/workflow/supervisor-config.json**: Defines how supervisor routes messages to agents
- **ica-schemas/ontology/onboarding-ontology.json**: Complete 90-day onboarding knowledge structure
- **ica-schemas/mcp/mcp-server-config.json**: MCP protocol configuration for ICA Context Studio

### Documentation Critical Files

- **docs/architecture/system-architecture.md**: Complete system design and component interaction
- **docs/api/ica-workflow-integration.md**: How to integrate with ICA Workflow API
- **docs/deployment/local-setup.md**: Step-by-step local development environment setup
