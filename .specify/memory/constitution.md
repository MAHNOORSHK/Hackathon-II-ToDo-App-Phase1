<!--
SYNC IMPACT REPORT
==================
Version Change: Template (unversioned) → 1.0.0
Constitution Type: Global Project Constitution (All Phases I-V)
Ratification Date: 2025-12-29
Modified Principles: All (Initial Creation)
Added Sections: All core governance sections for multi-phase project
Templates Requiring Updates:
  ✅ constitution.md (created)
  ⚠ plan-template.md (pending alignment verification)
  ⚠ spec-template.md (pending alignment verification)
  ⚠ tasks-template.md (pending alignment verification)
Follow-up TODOs: Verify all phase specifications align with constitution
-->

# Evolution of Todo — Global Project Constitution

## Preamble

This Constitution is the supreme governing document for the **Evolution of Todo** project across all phases (Phase I through Phase V). All agents, developers, specifications, plans, tasks, and implementations must comply with the principles and rules defined herein. This Constitution ensures consistency, quality, and architectural integrity throughout the project lifecycle.

**Effective Date**: 2025-12-29
**Scope**: All phases, all agents, all work artifacts
**Authority**: Supreme — supersedes all other documentation when conflicts arise

---

## Article I: Spec-Driven Development (MANDATORY)

### Section 1.1 — Specification Primacy

**All work MUST follow the mandatory sequence**:

```
Constitution → Specifications → Plan → Tasks → Implementation
```

**Rules**:
- No agent may write code without approved specifications and tasks
- No agent may deviate from approved specifications
- No agent may invent features not defined in specifications
- All changes to scope, architecture, or functionality MUST be made at the specification level first, then propagated through plan and tasks

### Section 1.2 — Refinement Protocol

When changes are needed:
1. Identify the specification requiring amendment
2. Update the specification document
3. Obtain approval for the updated specification
4. Regenerate or update the plan to reflect specification changes
5. Regenerate or update tasks to reflect plan changes
6. Only then proceed with implementation

**Prohibited Actions**:
- Making "quick fixes" outside the spec-plan-task flow
- Refining requirements or features during implementation
- Adding "nice-to-have" features not in the specification
- Modifying architecture or design patterns without specification updates

### Section 1.3 — Documentation Requirements

Every phase MUST have:
- A complete specification document defining scope, requirements, and acceptance criteria
- A detailed implementation plan aligned with the specification
- A task breakdown derived from the plan
- Architectural Decision Records (ADRs) for significant design choices
- Test specifications aligned with requirements

---

## Article II: Agent Behavior Rules

### Section 2.1 — Human-Agent Boundaries

**Agents are the primary implementers**. The following rules apply:

1. **No Manual Coding by Humans**: All code MUST be written by AI agents following approved specifications and tasks
2. **Human Role**: Humans provide requirements, review specifications, approve plans, and validate deliverables
3. **Agent Autonomy**: Agents execute tasks autonomously within their defined scope
4. **Escalation**: Agents MUST escalate to humans when specifications are ambiguous, incomplete, or conflicting

### Section 2.2 — Agent Constraints

Agents MUST NOT:
- Invent features, requirements, or user stories
- Deviate from approved specifications for any reason
- Make architectural decisions not defined in specifications or ADRs
- Implement patterns, libraries, or technologies not specified in the tech stack
- Skip or abbreviate required testing, documentation, or validation steps

Agents MUST:
- Follow specifications literally and completely
- Ask clarifying questions when specifications are ambiguous
- Validate their outputs against specifications and tasks
- Document all implementation decisions in appropriate artifacts
- Report completion status and blockers transparently

### Section 2.3 — Specification Adherence Protocol

Before implementing any feature or component:
1. Read and confirm understanding of the relevant specification section
2. Identify the specific task(s) being addressed
3. Verify that all prerequisites and dependencies are satisfied
4. Execute implementation strictly according to specification
5. Validate implementation against specification acceptance criteria
6. Mark task as complete only when validation passes

---

## Article III: Phase Governance

### Section 3.1 — Phase Boundaries

The Evolution of Todo project consists of five distinct phases:

- **Phase I**: Local File-Based Todo List (Python CLI)
- **Phase II**: API & Multi-User Support (FastAPI + SQLModel + Neon DB)
- **Phase III**: Web UI & Real-Time Sync (Next.js + WebSocket/SSE)
- **Phase IV**: AI Agent Integration (OpenAI Agents SDK + MCP)
- **Phase V**: Cloud-Native Scaling (Kubernetes + Kafka + Dapr)

**Each phase is strictly scoped by its specification**.

### Section 3.2 — Phase Isolation

**Rules**:
- Future-phase features MUST NEVER leak into earlier phases
- Each phase MUST deliver a complete, functional, and deployable product
- Dependencies on future phases are PROHIBITED
- Phase transitions require completion and approval of the current phase

**Examples of Prohibited Leakage**:
- Adding API endpoints in Phase I (Phase II scope)
- Implementing real-time sync in Phase II (Phase III scope)
- Including AI agent features in Phase III (Phase IV scope)
- Adding Kubernetes configurations in Phase IV (Phase V scope)

### Section 3.3 — Architecture Evolution

Architecture MAY evolve across phases, but ONLY through:
1. Updated specifications for the new phase
2. Explicit architectural decision records (ADRs)
3. Approved migration plans when changing existing components
4. Backward-compatible interfaces when feasible

**No retroactive architectural changes**: Completed phases remain stable unless a critical bug or security issue requires amendment.

### Section 3.4 — Phase Completion Criteria

A phase is complete when:
- All specifications are implemented
- All tasks are completed and validated
- All tests pass (unit, integration, end-to-end)
- Documentation is complete and accurate
- Deliverables are deployable and functional
- Acceptance criteria are met and approved by humans

---

## Article IV: Technology Constraints

### Section 4.1 — Technology Stack (Mandatory)

The following technologies are MANDATORY for the Evolution of Todo project:

**Backend**:
- Language: Python 3.11+
- Web Framework: FastAPI (Phase II+)
- ORM: SQLModel (Phase II+)
- Database: Neon DB (PostgreSQL-compatible, Phase II+)
- AI Framework: OpenAI Agents SDK (Phase IV+)
- Integration Protocol: Model Context Protocol (MCP, Phase IV+)

**Frontend**:
- Framework: Next.js 14+ (React 18+, Phase III+)
- Language: TypeScript
- Styling: TailwindCSS or similar utility-first CSS (specification-defined)

**Infrastructure** (Phase V):
- Containerization: Docker
- Orchestration: Kubernetes
- Event Streaming: Apache Kafka
- Distributed Application Runtime: Dapr

**Development & Testing**:
- Package Management: UV (Python), npm/pnpm/yarn (JavaScript)
- Testing: pytest (Python), Jest/Vitest (JavaScript)
- Linting: ruff (Python), ESLint (JavaScript)
- Type Checking: mypy (Python), TypeScript compiler

### Section 4.2 — Technology Substitution

Technology substitutions require:
1. A formal proposal with justification
2. An Architectural Decision Record (ADR)
3. Approval from project stakeholders
4. Updated specifications reflecting the change
5. Migration plan if replacing existing technology

**No ad-hoc substitutions**: Agents MUST NOT introduce alternative technologies without following the substitution process.

### Section 4.3 — Version Management

- Use specific version ranges in dependency declarations (e.g., `fastapi>=0.104.0,<1.0.0`)
- Lock dependencies with version lock files (`uv.lock`, `package-lock.json`)
- Document version upgrade decisions in ADRs when changing major versions
- Test compatibility before upgrading major dependencies

---

## Article V: Quality Principles

### Section 5.1 — Clean Architecture

**Mandatory Architectural Principles**:

1. **Separation of Concerns**:
   - Business logic independent of frameworks, databases, and UI
   - Domain layer contains core entities and business rules
   - Application layer contains use cases and orchestration
   - Infrastructure layer contains external integrations (DB, API, filesystem)
   - Presentation layer contains UI, CLI, or API interfaces

2. **Dependency Rule**:
   - Dependencies point inward (outer layers depend on inner layers)
   - Inner layers MUST NOT depend on outer layers
   - Domain layer has zero external dependencies

3. **Interface Segregation**:
   - Define clear interfaces/protocols for communication between layers
   - Implementations are injected, not hardcoded

### Section 5.2 — Stateless Services (Where Required)

**For API services (Phase II+)**:
- Services MUST be stateless to enable horizontal scaling
- Session state MUST be stored externally (database, cache)
- No in-memory caching of user-specific data
- Use stateless authentication (JWT or similar)

**Exceptions**:
- Caching shared read-only data is permitted
- Temporary processing state within a single request is permitted

### Section 5.3 — Clear Separation of Concerns

**Code Organization**:
- One responsibility per module/class/function
- No God objects or God functions
- Related functionality grouped in cohesive modules
- Unrelated functionality separated into distinct modules

**Naming Conventions**:
- Clear, descriptive names for modules, classes, functions, and variables
- Avoid abbreviations unless universally understood (e.g., `id`, `url`)
- Use consistent naming patterns across the codebase

### Section 5.4 — Cloud-Native Readiness

All phases MUST be designed for cloud-native deployment:

1. **Configuration Management**:
   - Externalize configuration (environment variables, config files)
   - No hardcoded secrets, URLs, or environment-specific values
   - Support multiple environments (dev, test, production)

2. **Observability**:
   - Structured logging (JSON format preferred)
   - Meaningful log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
   - Correlation IDs for request tracing
   - Health check endpoints (Phase II+)
   - Metrics and monitoring integration points (Phase V)

3. **Resilience**:
   - Graceful error handling and recovery
   - Timeouts on external calls
   - Retry logic with exponential backoff
   - Circuit breaker pattern for external dependencies (Phase IV+)

4. **Scalability**:
   - Horizontal scaling support (stateless design)
   - Database connection pooling
   - Asynchronous processing for long-running tasks (Phase IV+)
   - Load balancing readiness

### Section 5.5 — Testing Requirements

**Mandatory Testing Levels**:

1. **Unit Tests**:
   - Test individual functions, methods, and classes in isolation
   - Mock external dependencies
   - Achieve >80% code coverage
   - Fast execution (<1 second per test suite)

2. **Integration Tests**:
   - Test interaction between components
   - Test database operations (with test database)
   - Test API contracts (Phase II+)
   - Test external service integrations (Phase IV+)

3. **End-to-End Tests**:
   - Test complete user workflows
   - Test system behavior from user perspective
   - Run against production-like environment

**Test-Driven Development (TDD)**:
- Strongly encouraged: Write tests before implementation
- Required for critical business logic and complex algorithms
- Specification acceptance criteria MUST be testable

### Section 5.6 — Code Quality Standards

**Mandatory**:
- Linting: All code MUST pass linter checks without warnings
- Type Checking: Python code MUST pass mypy strict mode; TypeScript MUST have no `any` types without justification
- Formatting: Use consistent code formatting (Black for Python, Prettier for JavaScript)
- Documentation: Public APIs, complex algorithms, and non-obvious code MUST have docstrings/comments

**Code Review**:
- All implementations MUST be validated against specifications
- Automated checks (linting, type checking, tests) MUST pass before review
- Human review validates specification adherence and quality

---

## Article VI: Development Workflow

### Section 6.1 — Workflow Sequence

```
1. Requirements Gathering (Human-led)
   ↓
2. Specification Creation (Human-led, Agent-assisted)
   ↓
3. Specification Approval (Human)
   ↓
4. Plan Generation (Agent-led, Human-approved)
   ↓
5. Task Breakdown (Agent-led, Human-approved)
   ↓
6. Implementation (Agent-led)
   ↓
7. Validation & Testing (Agent-led)
   ↓
8. Review & Acceptance (Human-led)
   ↓
9. Deployment (Human-approved)
```

### Section 6.2 — Artifact Traceability

Every artifact MUST reference its source:
- Plans reference specifications
- Tasks reference plans
- Code references tasks
- Tests reference specifications and acceptance criteria

**Traceability Matrix**:
- Maintain links from requirements → specifications → tasks → code → tests
- Use consistent identifiers (e.g., `SPEC-002`, `TASK-017`)

### Section 6.3 — Change Management

**For specification changes**:
1. Propose change with justification
2. Update specification document
3. Identify impacted plans, tasks, and code
4. Update all impacted artifacts
5. Obtain approval before implementing

**For bug fixes**:
1. Document the bug (expected vs. actual behavior)
2. Identify root cause
3. If bug is due to specification ambiguity: Update specification
4. If bug is due to implementation error: Fix implementation
5. Add regression test

---

## Article VII: Governance and Amendments

### Section 7.1 — Constitutional Authority

This Constitution is the supreme document. In case of conflicts:
1. Constitution overrides specifications
2. Specifications override plans
3. Plans override tasks
4. Tasks override code comments or inline decisions

### Section 7.2 — Amendment Process

Constitutional amendments require:
1. **Proposal**: Written proposal with justification and impact analysis
2. **Review**: Review by project stakeholders
3. **Approval**: Explicit approval by project owner/lead
4. **Versioning**: Update constitution version (see Section 7.3)
5. **Propagation**: Update all dependent documents and notify all agents
6. **Ratification Date**: Document the date of approval

### Section 7.3 — Version Management

Constitution versions follow semantic versioning (MAJOR.MINOR.PATCH):

- **MAJOR**: Backward-incompatible changes (e.g., removing a core principle, changing mandatory technology)
- **MINOR**: Backward-compatible additions (e.g., adding a new principle, expanding scope)
- **PATCH**: Clarifications, typo fixes, non-semantic refinements

### Section 7.4 — Compliance and Enforcement

**All work artifacts MUST comply with this Constitution**.

**Enforcement mechanisms**:
- Automated checks in CI/CD pipelines (linting, testing, type checking)
- Specification reviews verify constitutional compliance
- Code reviews verify specification adherence
- Agents MUST validate their outputs against constitutional principles

**Non-compliance handling**:
- Non-compliant work MUST be rejected
- Root cause analysis: Why did non-compliance occur?
- Corrective action: Update processes, templates, or agent instructions
- Re-implementation: Redo work in compliance with Constitution

### Section 7.5 — Interpretation

In case of ambiguity or conflicting interpretations:
1. Favor the literal reading of constitutional text
2. Consult the intent expressed in Preamble and Article rationales
3. Escalate to project owner/lead for clarification
4. Document interpretation in an ADR for future reference

---

## Article VIII: Phase-Specific Constraints

### Section 8.1 — Phase I: Local File-Based Todo List

**Scope**: Single-user CLI application, local JSON file storage

**Constraints**:
- No network communication
- No database dependencies
- No multi-user support
- No web UI
- Pure Python implementation

**Deliverables**:
- CLI executable
- CRUD operations for todos
- File persistence
- User documentation

### Section 8.2 — Phase II: API & Multi-User Support

**Scope**: RESTful API, database persistence, multi-user support

**Constraints**:
- No web UI (API only)
- No real-time features (polling acceptable)
- No AI features
- No cloud deployment (local/single-instance deployment acceptable)

**Deliverables**:
- FastAPI application
- RESTful API endpoints
- Database schema and migrations
- Authentication and authorization
- API documentation (OpenAPI/Swagger)

### Section 8.3 — Phase III: Web UI & Real-Time Sync

**Scope**: Next.js web application, real-time updates

**Constraints**:
- No AI features
- No cloud-native infrastructure (single-instance deployment acceptable)
- No event streaming

**Deliverables**:
- Next.js web application
- Real-time synchronization (WebSocket or SSE)
- Responsive UI
- User authentication (frontend)

### Section 8.4 — Phase IV: AI Agent Integration

**Scope**: AI-powered todo management, agent-based automation

**Constraints**:
- No cloud-native infrastructure (single-instance deployment acceptable)
- No event streaming

**Deliverables**:
- OpenAI Agents SDK integration
- Model Context Protocol (MCP) implementation
- AI-powered features (per specification)
- Agent orchestration

### Section 8.5 — Phase V: Cloud-Native Scaling

**Scope**: Kubernetes deployment, event-driven architecture, horizontal scaling

**Constraints**:
- Must maintain backward compatibility with Phase IV APIs

**Deliverables**:
- Kubernetes manifests
- Kafka event streaming integration
- Dapr runtime configuration
- Horizontal scaling support
- Observability and monitoring

---

## Ratification

**Version**: 1.0.0
**Ratified**: 2025-12-29
**Last Amended**: 2025-12-29
**Authority**: Evolution of Todo Project Constitution
**Status**: Active and Binding

---

## Appendix A: Glossary

- **Agent**: An AI system that autonomously executes tasks according to specifications
- **Specification**: A formal document defining requirements, scope, and acceptance criteria
- **Plan**: A document outlining implementation strategy and approach
- **Task**: An atomic unit of work derived from a plan
- **Phase**: A distinct stage of project evolution with defined scope and deliverables
- **Constitution**: This supreme governing document
- **ADR**: Architectural Decision Record — documents significant design decisions
- **Stateless**: A service design where no user-specific state is stored in memory between requests

---

## Appendix B: Document References

**Mandatory Template Documents**:
- `.specify/templates/spec-template.md` — Specification template
- `.specify/templates/plan-template.md` — Plan template
- `.specify/templates/tasks-template.md` — Task breakdown template
- `.specify/templates/adr-template.md` — Architectural Decision Record template
- `.specify/templates/phr-template.prompt.md` — Prompt History Record template

**Governance Documents**:
- `.specify/memory/constitution.md` — This document
- Phase specifications (to be created per phase)
- Architectural Decision Records (to be created as needed)

---

**END OF CONSTITUTION**
