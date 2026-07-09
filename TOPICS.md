# Backend Mastery Roadmap — Beyond Senior Engineer

A single-file-per-topic curriculum. Each item below is small enough to be its own runnable FastAPI (or language-agnostic) example. Organized from fundamentals → systems-level mastery.

---

## 1. Core Request Handling
- Path / query / body params, validation edge cases
- Pydantic models: validators, computed fields, nested models, generics
- Dependency injection (`Depends`, sub-dependencies, cached dependencies)
- Middleware (custom, ordering, short-circuiting)
- Background tasks
- Lifespan events (startup/shutdown, resource init)
- Custom exception handlers & problem-detail (RFC 7807) responses
- Request/response streaming
- Content negotiation (Accept headers, multiple response formats)

## 2. Authentication & Authorization
- API key auth
- JWT (access + refresh, rotation, revocation lists)
- OAuth2 (password, client credentials, authorization code + PKCE)
- Session/cookie auth
- RBAC vs ABAC vs ReBAC (relationship-based)
- Multi-tenancy auth patterns
- SSO / SAML basics
- CORS deep dive (preflight, credentials, wildcard pitfalls)
- CSRF protection
- Secrets management (env vars vs vault vs KMS)

## 3. Performance & Scalability
- Rate limiting: fixed window, sliding window, token bucket, leaky bucket
- Caching: in-memory, Redis, CDN edge caching, cache invalidation strategies
- HTTP caching (ETags, Cache-Control, conditional requests)
- Pagination: offset, cursor, keyset
- Async vs sync: event loop internals, blocking call pitfalls
- Connection pooling (DB, HTTP clients)
- Batching & request coalescing
- Load shedding / backpressure
- Horizontal scaling patterns (stateless services, sticky sessions)
- Read replicas & write/read splitting
- Database sharding strategies
- Compression (gzip, brotli) tradeoffs

## 4. Data & Persistence
- SQLAlchemy async engine/session lifecycle
- Migrations (Alembic): safe/zero-downtime migrations
- Transactions, isolation levels, deadlocks
- N+1 query problem + eager loading fixes
- Soft deletes, audit trails, optimistic locking
- Database indexing strategy (B-tree, GIN, partial indexes)
- Query performance analysis (EXPLAIN ANALYZE)
- Outbox pattern (reliable event publishing)
- CQRS (command/query separation)
- Event sourcing basics
- Polyglot persistence (when to use SQL vs NoSQL vs graph vs time-series)

## 5. Real-Time & Async Work
- WebSockets (echo, broadcast, room management)
- Server-Sent Events
- Long polling vs WebSockets vs SSE tradeoffs
- Task queues (Celery, RQ, arq)
- Scheduled jobs (APScheduler, cron patterns)
- Message queues (RabbitMQ, Kafka basics — pub/sub vs work queues)
- Dead letter queues
- Exactly-once vs at-least-once delivery semantics

## 6. Resilience & Fault Tolerance
- Retry logic with exponential backoff + jitter
- Circuit breaker pattern
- Bulkhead isolation
- Idempotency keys
- Graceful shutdown & draining connections
- Timeouts at every layer (client, server, DB, upstream)
- Chaos engineering basics (fault injection)
- Disaster recovery / backup strategy
- Feature flags & kill switches

## 7. Observability
- Structured logging (JSON logs, correlation IDs)
- Distributed tracing (OpenTelemetry, trace context propagation)
- Metrics (Prometheus, RED/USE methods)
- Health checks: liveness vs readiness vs startup probes
- Alerting design (SLIs, SLOs, error budgets)
- Log aggregation patterns
- Debugging production issues without local repro

## 8. API Design
- REST maturity model (Richardson)
- Versioning strategies (URL, header, content negotiation)
- GraphQL vs REST vs gRPC tradeoffs
- File uploads/downloads (streaming, multipart, presigned URLs)
- Response models & serialization control
- OpenAPI/Swagger customization & contract-first design
- HATEOAS (when it's actually useful)
- Idempotent vs non-idempotent method design
- Bulk operations API design
- Webhooks (design, retries, signature verification)

## 9. Testing
- Unit vs integration vs contract vs e2e tests
- TestClient basics, dependency overrides
- Mocking external services
- Testing async code
- Property-based testing (Hypothesis)
- Load testing (Locust, k6)
- Test data management (factories, fixtures)
- Contract testing (Pact) for microservices

## 10. Security Beyond Auth
- Input sanitization & injection prevention (SQLi, NoSQLi, command injection)
- SSRF prevention
- Security headers (HSTS, CSP, X-Frame-Options)
- Dependency vulnerability scanning
- Rate-limit-based abuse prevention (bot detection)
- Encryption at rest & in transit
- PII handling & data classification
- OWASP Top 10 walkthrough with FastAPI examples

## 11. Architecture & System Design
- Monolith vs modular monolith vs microservices tradeoffs
- Domain-driven design basics (bounded contexts, aggregates)
- Hexagonal / clean architecture in a FastAPI project
- Service-to-service communication (sync HTTP vs async messaging)
- API gateway patterns
- Backend-for-frontend (BFF) pattern
- Strangler fig pattern for legacy migration
- Saga pattern for distributed transactions
- Multi-region architecture & data residency

## 12. Infrastructure & DevOps Literacy
- Containerization (Dockerfile best practices for Python)
- Orchestration basics (Kubernetes: deployments, services, ingress)
- CI/CD pipeline design
- Blue-green & canary deployments
- Infrastructure as code (Terraform basics)
- Environment parity (dev/staging/prod)
- Secrets & config management in deployment
- Autoscaling policies (CPU vs custom metrics)

## 13. Protocols & Networking Fundamentals
- HTTP/1.1 vs HTTP/2 vs HTTP/3 differences
- TCP vs UDP, when it matters
- TLS handshake basics
- DNS resolution & propagation
- Reverse proxies & load balancers (Nginx, Envoy)
- gRPC fundamentals & protobuf

## 14. Cost, Capacity & Judgment (what separates senior from staff+)
- Back-of-envelope capacity planning
- Cost-aware architecture decisions (managed vs self-hosted)
- Technical debt tradeoff evaluation
- Writing design docs / RFCs
- Postmortems & blameless incident review
- Mentoring through code review (not just writing code)
- Knowing when NOT to add complexity (YAGNI in practice)
