# Backend Mastery Roadmap — Beyond Senior Engineer

A single-file-per-topic curriculum. Each item below is small enough to be its own runnable FastAPI (or language-agnostic) example. Organized from fundamentals → systems-level mastery.

Check items off as you build a working example for each.

---

## 1. Core Request Handling
- [ ] 1. Path / query / body params
- [x] 2. Pydantic models: validators, computed fields, nested models, generics
- [ ] 3. Dependency injection (`Depends`, sub-dependencies, cached dependencies)
- [ ] 4. Middleware (custom, ordering, short-circuiting)
- [ ] 5. Background tasks
- [ ] 6. Lifespan events (startup/shutdown, resource init)
- [ ] 7. Custom exception handlers & problem-detail (RFC 7807) responses
- [ ] 8. Request/response streaming
- [ ] 9. Content negotiation (Accept headers, multiple response formats)
- [ ] 10. Starlette internals: `Route`/`Mount` tree, how FastAPI wraps Starlette
- [ ] 11. ASGI protocol mechanics: scope/receive/send, lifespan spec
- [ ] 12. Custom `APIRoute` classes for cross-cutting request logic
- [ ] 13. `Request` object internals (state, stream reuse, form parsing)

## 2. Authentication & Authorization
- [ ] 1. API key auth
- [ ] 2. JWT (access + refresh, rotation, revocation lists)
- [ ] 3. OAuth2 (password, client credentials, authorization code + PKCE)
- [ ] 4. Session/cookie auth
- [ ] 5. RBAC vs ABAC vs ReBAC (relationship-based)
- [ ] 6. Multi-tenancy auth patterns
- [ ] 7. SSO / SAML basics
- [ ] 8. CORS deep dive (preflight, credentials, wildcard pitfalls)
- [ ] 9. CSRF protection
- [ ] 10. Secrets management (env vars vs vault vs KMS)
- [ ] 11. `fastapi-users` library: pluggable auth backends, user managers
- [ ] 12. `Security()` vs `Depends()` and OpenAPI security scheme generation

## 3. Performance & Scalability
- [ ] 1. Rate limiting: fixed window, sliding window, token bucket, leaky bucket
- [ ] 2. Caching: in-memory, Redis, CDN edge caching, cache invalidation strategies
- [ ] 3. HTTP caching (ETags, Cache-Control, conditional requests)
- [ ] 4. Pagination: offset, cursor, keyset
- [ ] 5. Async vs sync: event loop internals, blocking call pitfalls
- [ ] 6. Connection pooling (DB, HTTP clients)
- [ ] 7. Batching & request coalescing
- [ ] 8. Load shedding / backpressure
- [ ] 9. Horizontal scaling patterns (stateless services, sticky sessions)
- [ ] 10. Read replicas & write/read splitting
- [ ] 11. Database sharding strategies
- [ ] 12. Compression (gzip, brotli) tradeoffs
- [ ] 13. `orjson`/`ujson` response class swaps and serialization benchmarking
- [ ] 14. `uvloop` + `httptools` tuning, worker count math (`(2 × CPU) + 1`)
- [ ] 15. `fastapi-cache2` / `fastapi-limiter` for drop-in caching & rate limiting
- [ ] 16. Profiling FastAPI apps end-to-end (`py-spy`, `austin`, `asyncio` debug mode)

## 4. Data & Persistence
- [ ] 1. SQLAlchemy async engine/session lifecycle
- [ ] 2. Migrations (Alembic): safe/zero-downtime migrations
- [ ] 3. Transactions, isolation levels, deadlocks
- [ ] 4. N+1 query problem + eager loading fixes
- [ ] 5. Soft deletes, audit trails, optimistic locking
- [ ] 6. Database indexing strategy (B-tree, GIN, partial indexes)
- [ ] 7. Query performance analysis (EXPLAIN ANALYZE)
- [ ] 8. Outbox pattern (reliable event publishing)
- [ ] 9. CQRS (command/query separation)
- [ ] 10. Event sourcing basics
- [ ] 11. Polyglot persistence (when to use SQL vs NoSQL vs graph vs time-series)
- [ ] 12. SQLAlchemy 2.0 style: `Mapped[]`/`mapped_column`, declarative typing end-to-end
- [ ] 13. `AsyncSession` scoping patterns per-request (dependency-yielded session, `async_sessionmaker`)
- [ ] 14. Relationship loading strategies (`selectinload`, `joinedload`, `subqueryload`, `lazy="raise"` to catch N+1 in CI)
- [ ] 15. SQLAlchemy Core (`select()`, `insert().returning()`) for high-perf bulk ops vs ORM
- [ ] 16. Repository pattern wrapping SQLAlchemy sessions (keeping routers DB-agnostic)
- [ ] 17. Alembic autogenerate pitfalls (naming conventions, `compare_type`, custom types)
- [ ] 18. Multi-tenant schema strategies in SQLAlchemy (schema-per-tenant, RLS with `execution_options`)
- [ ] 19. `SQLModel` vs raw SQLAlchemy + Pydantic — where each wins
- [ ] 20. Async driver internals: `asyncpg` vs `psycopg[binary,pool]` tradeoffs

## 5. Real-Time & Async Work
- [ ] 1. WebSockets (echo, broadcast, room management)
- [ ] 2. Server-Sent Events
- [ ] 3. Long polling vs WebSockets vs SSE tradeoffs
- [ ] 4. Task queues (Celery, RQ, arq)
- [ ] 5. Scheduled jobs (APScheduler, cron patterns)
- [ ] 6. Message queues (RabbitMQ, Kafka basics — pub/sub vs work queues)
- [ ] 7. Dead letter queues
- [ ] 8. Exactly-once vs at-least-once delivery semantics
- [ ] 9. `taskiq`/`arq` as async-native alternatives to Celery for FastAPI apps
- [ ] 10. Sharing Pydantic schemas between FastAPI routes and background workers

## 6. Resilience & Fault Tolerance
- [ ] 1. Retry logic with exponential backoff + jitter
- [ ] 2. Circuit breaker pattern
- [ ] 3. Bulkhead isolation
- [ ] 4. Idempotency keys
- [ ] 5. Graceful shutdown & draining connections
- [ ] 6. Timeouts at every layer (client, server, DB, upstream)
- [ ] 7. Chaos engineering basics (fault injection)
- [ ] 8. Disaster recovery / backup strategy
- [ ] 9. Feature flags & kill switches
- [ ] 10. `tenacity` library patterns for retries inside async dependencies/services
- [ ] 11. Graceful lifespan shutdown ordering (drain DB pool → close broker → exit)

## 7. Observability
- [ ] 1. Structured logging (JSON logs, correlation IDs)
- [ ] 2. Distributed tracing (OpenTelemetry, trace context propagation)
- [ ] 3. Metrics (Prometheus, RED/USE methods)
- [ ] 4. Health checks: liveness vs readiness vs startup probes
- [ ] 5. Alerting design (SLIs, SLOs, error budgets)
- [ ] 6. Log aggregation patterns
- [ ] 7. Debugging production issues without local repro
- [ ] 8. `structlog` + FastAPI middleware for request-scoped context binding
- [ ] 9. `prometheus-fastapi-instrumentator` setup and custom metric buckets
- [ ] 10. OpenTelemetry auto-instrumentation for FastAPI + SQLAlchemy + httpx
- [ ] 11. Sentry SDK integration (breadcrumbs, performance monitoring, release tracking)

## 8. API Design
- [ ] 1. REST maturity model (Richardson)
- [ ] 2. Versioning strategies (URL, header, content negotiation)
- [ ] 3. GraphQL vs REST vs gRPC tradeoffs
- [ ] 4. File uploads/downloads (streaming, multipart, presigned URLs)
- [ ] 5. Response models & serialization control
- [ ] 6. OpenAPI/Swagger customization & contract-first design
- [ ] 7. HATEOAS (when it's actually useful)
- [ ] 8. Idempotent vs non-idempotent method design
- [ ] 9. Bulk operations API design
- [ ] 10. Webhooks (design, retries, signature verification)
- [ ] 11. Pydantic v2 serialization control: `model_dump(mode="json")`, `by_alias`, exclude/include sets, `computed_field`
- [ ] 12. Generic response envelopes with `Generic[T]` Pydantic models
- [ ] 13. Strawberry-GraphQL mounted inside a FastAPI app
- [ ] 14. gRPC service alongside a FastAPI app (shared domain logic)
- [ ] 15. Auto-generating typed API clients from FastAPI's OpenAPI schema (`openapi-python-client`)

## 9. Testing
- [ ] 1. Unit vs integration vs contract vs e2e tests
- [ ] 2. TestClient basics, dependency overrides
- [ ] 3. Mocking external services
- [ ] 4. Testing async code
- [ ] 5. Property-based testing (Hypothesis)
- [ ] 6. Load testing (Locust, k6)
- [ ] 7. Test data management (factories, fixtures)
- [ ] 8. Contract testing (Pact) for microservices
- [ ] 9. `httpx.AsyncClient` + `ASGITransport` for true async endpoint testing
- [ ] 10. `pytest-asyncio` vs `anyio` pytest plugin (fixture scoping gotchas)
- [ ] 11. `testcontainers-python` for real Postgres/Redis/Kafka in CI
- [ ] 12. `respx` for mocking outbound `httpx` calls
- [ ] 13. `factory_boy` + `SQLAlchemy` async session factories for test data
- [ ] 14. Testing Alembic migrations (upgrade/downgrade round-trip in CI)

## 10. Security Beyond Auth
- [ ] 1. Input sanitization & injection prevention (SQLi, NoSQLi, command injection)
- [ ] 2. SSRF prevention
- [ ] 3. Security headers (HSTS, CSP, X-Frame-Options)
- [ ] 4. Dependency vulnerability scanning
- [ ] 5. Rate-limit-based abuse prevention (bot detection)
- [ ] 6. Encryption at rest & in transit
- [ ] 7. PII handling & data classification
- [ ] 8. OWASP Top 10 walkthrough with FastAPI examples
- [ ] 9. Pydantic as a security boundary (strict mode, forbidding extra fields, mass-assignment prevention)
- [ ] 10. `pip-audit`/`safety` + Dependabot wired into CI for FastAPI dependency trees

## 11. Architecture & System Design
- [ ] 1. Monolith vs modular monolith vs microservices tradeoffs
- [ ] 2. Domain-driven design basics (bounded contexts, aggregates)
- [ ] 3. Hexagonal / clean architecture in a FastAPI project
- [ ] 4. Service-to-service communication (sync HTTP vs async messaging)
- [ ] 5. API gateway patterns
- [ ] 6. Backend-for-frontend (BFF) pattern
- [ ] 7. Strangler fig pattern for legacy migration
- [ ] 8. Saga pattern for distributed transactions
- [ ] 9. Multi-region architecture & data residency
- [ ] 10. Structuring large FastAPI codebases (routers/services/repositories/schemas layering without circular imports)
- [ ] 11. `dependency-injector` library for wiring services/repositories outside of `Depends()`
- [ ] 12. Splitting a monolithic FastAPI app into routers-as-plugins for team ownership boundaries

## 12. Infrastructure & DevOps Literacy
- [ ] 1. Containerization (Dockerfile best practices for Python)
- [ ] 2. Orchestration basics (Kubernetes: deployments, services, ingress)
- [ ] 3. CI/CD pipeline design
- [ ] 4. Blue-green & canary deployments
- [ ] 5. Infrastructure as code (Terraform basics)
- [ ] 6. Environment parity (dev/staging/prod)
- [ ] 7. Secrets & config management in deployment
- [ ] 8. Autoscaling policies (CPU vs custom metrics)
- [ ] 9. Multi-stage Docker builds for FastAPI (slim final image, `uv`/`poetry export` for reproducible installs)
- [ ] 10. Gunicorn + Uvicorn worker process model in containers (vs plain Uvicorn with K8s-level replica scaling)
- [ ] 11. `pydantic-settings` layered config across Docker/K8s environments (env vars, secret mounts, `.env` precedence)

## 13. Protocols & Networking Fundamentals
- [ ] 1. HTTP/1.1 vs HTTP/2 vs HTTP/3 differences
- [ ] 2. TCP vs UDP, when it matters
- [ ] 3. TLS handshake basics
- [ ] 4. DNS resolution & propagation
- [ ] 5. Reverse proxies & load balancers (Nginx, Envoy)
- [ ] 6. gRPC fundamentals & protobuf

## 14. Cost, Capacity & Judgment (what separates senior from staff+)
- [ ] 1. Back-of-envelope capacity planning
- [ ] 2. Cost-aware architecture decisions (managed vs self-hosted)
- [ ] 3. Technical debt tradeoff evaluation
- [ ] 4. Writing design docs / RFCs
- [ ] 5. Postmortems & blameless incident review
- [ ] 6. Mentoring through code review (not just writing code)
- [ ] 7. Knowing when NOT to add complexity (YAGNI in practice)

## 15. FastAPI & Ecosystem Deep Internals
*The layer most engineers skip — understanding this is what separates "uses FastAPI" from "masters FastAPI."*
- [ ] 1. How FastAPI builds the dependency graph at startup (solving `Depends()` trees, caching per-request)
- [ ] 2. Pydantic v2's Rust core (`pydantic-core`): why validation got 5-50x faster, and what still runs in Python
- [ ] 3. How FastAPI derives OpenAPI schemas from Pydantic models (`model_json_schema`, `$ref` resolution, examples)
- [ ] 4. Starlette's middleware stack ordering (why the last-added middleware runs first) and `ExceptionMiddleware` placement
- [ ] 5. Request body parsing internals: how FastAPI decides Pydantic model vs `Form`/`File` vs raw `Request`
- [ ] 6. `sqladmin` for auto-generated admin panels over SQLAlchemy models
- [ ] 7. Custom Pydantic types (`Annotated` + `BeforeValidator`/`AfterValidator`) for reusable domain validation
- [ ] 8. FastAPI's dependency override system internals — building a full DI-based test harness
- [ ] 9. Building internal FastAPI plugins/extensions (shared router factories, common dependency bundles across services)
- [ ] 10. Reading and contributing to FastAPI/Starlette/SQLAlchemy source when docs run out — comfort navigating the actual codebases