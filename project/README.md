# StageLink Backend — Fusion-5

> **Initial Git commit: project scaffold.** This folder is the foundation of the five-member StageLink backend. Business modules are added separately in member stages 01–05. Do not deploy or migrate from partial stages.

## Project structure

```text
fusion5-backend-stagelink/
├── backend/
│   ├── api/src/     # NestJS API; member modules arrive in later stages
│   ├── worker/src/  # BullMQ worker
│   ├── shared/      # Database, Redis, config, logging, outbox
│   ├── prisma/      # Prisma schema and chronological migrations
│   ├── ai/          # AI service (Member 5)
│   ├── scripts/     # Setup, checks and automation
│   ├── tests/       # Backend tests
│   ├── package.json
│   └── package-lock.json
├── contracts/       # Generated OpenAPI contract (delivered on integration)
├── packages/        # Generated frontend API types (delivered on integration)
├── docs/backend/    # Technical and operational documentation
├── infra/           # Docker Compose and hosting
├── .github/workflows/backend.yml
├── .gitignore
└── README.md
```

## Five owners and branches

| Stage | Member | Scope | Branch |
|---|---|---|---|
| 01 | Kodikara | Auth, visitors, customers, profiles, media, briefs | `feature-visitor` |
| 02 | Pabara | Artists, gigs, portfolio, provider availability | `feature-artist` |
| 03 | Disanayaka | Renters, equipment, inventory, inspections | `feature-renter` |
| 04 | Hesitha | Bookings, real-time chat, payments, settlement | `feature-booking` |
| 05 | Hettiarachchi | Admin, support, analytics, AI, contracts | `feature-admin` |

## Environment and validation

Use **Node.js 24.22.1 or compatible 24.x** and the lockfile. Once all member stages are integrated:

```bash
cd backend
npm ci
npm run db:generate
npm run typecheck
npm test
```

Do **not** run Prisma migrations against a real database before integrating all six stages and reviewing migration history. Do not commit `.env` credentials.

## Integration policy

Apply stages 00 → 01 → 02 → 03 → 04 → 05 in order on an initially empty repo/integration branch. `apply_member.py` performs safe, hash-checked local writes only (no `git add`, commit or push). These stage overlays are only for a NEW, EMPTY Git repository; do not apply to a pre-existing integrated backend. Shared `app.ts`, `schema.prisma`, and worker entry point are cumulative integration files; their snapshots do not prove historical authorship.

**Repository:** create a NEW, empty repository in your GitHub organization (do not initialize with README).

The original uploaded `README.md` is restored exactly in Stage 05. The team-supplied showcase README draft is also included as an optional standalone document at the distribution root.


---

## Full-project README supplied by the team (for reference after integration)

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0f19,30:171d32,70:27214e,100:0b0f19&height=190&section=header&text=STAGELINK&fontSize=68&fontColor=f1f5f9&fontAlignY=38&desc=Backend%20Services%20for%20Live%20Entertainment&descAlignY=62&descSize=18" width="100%" alt="StageLink Backend"/>

# StageLink Backend

**Talent discovery · Equipment rentals · Booking workflows · Payments · AI services**

[![Backend CI](https://github.com/fusion5-labs/fusion5-backend-stagelink/actions/workflows/backend.yml/badge.svg?branch=main)](https://github.com/fusion5-labs/fusion5-backend-stagelink/actions/workflows/backend.yml)
[![Frontend](https://img.shields.io/badge/Companion-Frontend-818cf8?style=for-the-badge&logo=github)](https://github.com/fusion5-labs/fusion5-frontend-stagelink)

![Node.js](https://img.shields.io/badge/Node.js-24-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![NestJS](https://img.shields.io/badge/NestJS-12-E0234E?style=for-the-badge&logo=nestjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Prisma](https://img.shields.io/badge/Prisma-7-2D3748?style=for-the-badge&logo=prisma&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Python_3.12-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-7.4-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

## 📖 Executive Summary

**StageLink** connects event organizers, performing artists and equipment providers. This repository implements the backend for accounts, discovery, listings, availability, booking negotiations, payments, media, support and administration.

The system combines a **NestJS REST and Socket.IO API**, a **BullMQ background worker**, and an **internal Python FastAPI service**. PostgreSQL stores application data through Prisma, Redis supports queues and rate limiting, and an S3-compatible adapter stores private media.

This guide describes the **complete integrated backend**. Individual member overlays are contribution packages and may depend on modules supplied by other members. The frontend lives in [fusion5-frontend-stagelink](https://github.com/fusion5-labs/fusion5-frontend-stagelink).

## 🌟 Core Pillars

| Pillar | Backend responsibility |
| --- | --- |
| 🎭 Talent & equipment | Published catalogs, artist packages, rental inventory, provider profiles and availability |
| 💬 Booking & negotiation | Booking requests, versioned quotations, messages and authenticated real-time updates |
| 💳 Payments & settlement | Payment orders, provider webhooks, refunds, payout workflows and reconciliation |
| 📑 Media & documents | Private uploads, processed derivatives, booking documents and authorized downloads |

## ⚡ Key Innovations

<details>
<summary><b>🔐 Accounts, consent and verified access</b></summary>

Authentication and profile modules support account verification, role checks, CSRF protection, rate limiting, SMS consent and contact verification. Public discovery exposes published, approved information while private operations enforce account access.

</details>

<details>
<summary><b>💬 Stateful booking and real-time collaboration</b></summary>

Booking requests, quotations, reservations, completion, inspections and disputes form an explicit workflow. Socket.IO supports booking chat and support updates alongside the REST API.

</details>

<details>
<summary><b>📬 Transactional outbox and background processing</b></summary>

The worker dispatches outbox events through Redis-backed queues and processes mail, media and scheduled communications. Database readiness checks help prevent services from operating against an unexpected migration version.

</details>

<details>
<summary><b>🤖 Internal AI service</b></summary>

FastAPI provides configured model previews, writing assistance and embedding capabilities. The API applies application permissions and usage limits. AI provider calls are opt-in and require credentials; the AI container has no public host port in the default Compose configuration.

</details>

## 🎭 The 5-Persona Architecture

```mermaid
flowchart TD
    Visitor[Visitor] --> Discovery[Public discovery API]
    Customer[Customer / Organizer] --> API[NestJS API and Socket.IO]
    Artist[Performing Artist] --> API
    Renter[Equipment Renter] --> API
    Admin[Administrator] --> API
    Discovery --> API
    API --> DB[(PostgreSQL / Prisma)]
    API --> Redis[(Redis)]
    API --> Storage[Private S3-compatible storage]
    API --> AI[Internal FastAPI service]
    Worker[BullMQ worker] --> DB
    Worker --> Redis
    Worker --> Storage
    Worker --> Mail[Mail and configured SMS providers]
```

| Role | Main backend journey |
| --- | --- |
| 👤 Visitor | Browse public talent and rental listings, search and register |
| 🎟️ Customer | Manage event briefs, drafts, saved items, inquiries, bookings and payments |
| 🎸 Artist | Manage provider profile, portfolio, gig packages, availability and quotations |
| 🔊 Equipment renter | Manage rental listings, stock, reservations, dispatch and inspections |
| 🛡️ Administrator | Review verification, support, disputes, reconciliation, analytics and AI operations |

## ✨ API Contracts, Security & Operations

- **REST API:** versioned routes under `/api/v1`; Swagger UI at `/api/docs`.
- **Contracts:** generated OpenAPI and TypeScript transport definitions keep frontend integrations aligned with the API.
- **Private media:** uploads and downloads are authorized; processing generates supported derivatives.
- **Readiness:** API and worker health checks include service and database compatibility checks.
- **Configuration:** use generated local environment files and explicit provider settings. Keep actual credentials out of source control.

## 👥 Fusion-5

Backend module ownership follows the five-member responsibility split. Shared integration files, including the application entry point, Prisma schema and worker, need coordinated changes.

| Member | Student | Backend scope |
| --- | --- | --- |
| **1 — Kodikara** | R S D P Kodikara · `244107G` | Authentication, visitor/customer journeys, profiles, media, event briefs/drafts/inquiries, saved items and consent/verification |
| **2 — Pabara** | K J T M Pabara · `244148G` | Artist and talent management, gig listings, packages, portfolio and availability |
| **3 — Disanayaka** | P D P Disanayaka · `244049E` | Renter storefronts, equipment/venue listings, specifications and inventory |
| **4 — Hesitha** | M W N Hesitha · `244076H` | Booking pipeline, real-time chat, quotations, payments and settlement |
| **5 — Hettiarachchi** | D J S Hettiarachchi · `244077L` | Administration, verification, support, analytics and the central AI service |

Student details follow the [frontend project documentation](https://github.com/fusion5-labs/fusion5-frontend-stagelink). Module ownership describes responsibilities, not historical authorship of every file.

## 📂 Project Architecture

<details>
<summary><b>📁 Expand the backend directory tree</b></summary>

```text
fusion5-backend-stagelink/
├── backend/
│   ├── api/src/
│   │   ├── auth/            # Accounts and authentication
│   │   ├── profiles/        # Member and provider profiles
│   │   ├── catalog/         # Search, gigs, rentals and saved items
│   │   ├── events/          # Event briefs, drafts and inquiries
│   │   ├── availability/    # Provider calendars
│   │   ├── bookings/        # Requests, quotations, chat and lifecycle
│   │   ├── payments/        # Orders, providers and settlement
│   │   ├── media/           # Uploads and private access
│   │   ├── operations/      # Platform operations
│   │   ├── ai/              # AI integration and recommendations
│   │   └── app.ts           # Application composition
│   ├── worker/src/          # Background processing
│   ├── shared/              # Config, resources and shared services
│   ├── prisma/migrations/   # Versioned database migrations
│   ├── prisma/schema.prisma
│   ├── ai/                  # FastAPI service, uv lockfile and tests
│   ├── scripts/             # Setup, contracts and validation tools
│   ├── tests/               # Node unit and integration tests
│   ├── Dockerfile
│   └── package.json
├── contracts/openapi.json
├── packages/contracts/src/api.d.ts
├── docs/backend/            # Setup, decisions and implementation evidence
├── infra/                   # Compose stacks and hosting configuration
└── .github/workflows/backend.yml
```

</details>

## 💰 Financial & Settlement Rules

| Concern | Implementation approach |
| --- | --- |
| Money representation | Amounts use integer minor units and explicit currency values |
| Payment lifecycle | Orders, provider evidence, refunds and reconciliation track explicit states |
| Booking settlement | Completion, disputes, deposits and payout operations apply workflow rules |
| Provider configuration | Stripe test and PayHere sandbox capabilities are explicitly configured |
| Production readiness | Successful CI does not establish live payment-provider approval or production readiness |

See [payment capabilities](docs/backend/Payment-Capabilities.md), the [completion backlog](docs/backend/StageLink-Completion-Backlog.md) and [implementation history](docs/backend/PROGRESS.md) for supported flows and outstanding operational evidence.

## 🚀 Getting Started

### ✅ Prerequisites

| Requirement | Version / use |
| --- | --- |
| Node.js | `>=24.22.1 <25`; see `backend/.node-version` |
| npm | Install dependencies using the committed `package-lock.json` |
| Docker and Compose | Local database, queue, storage, mail and application services |
| Python | `3.12` for host-side AI development; Docker supplies its own runtime |
| uv | `0.11.29`, matching CI, for host-side AI dependency management |
| Media tools | FFmpeg and Poppler for host-side media/integration tests; included in the backend Docker image |

### ⚙️ Installation & Local Setup

From a fresh checkout of the integrated repository:

```bash
git clone https://github.com/fusion5-labs/fusion5-backend-stagelink.git
cd fusion5-backend-stagelink

# Generate local environment files without displaying secrets.
node backend/scripts/setup-env.mjs

# Build services and apply migrations through the Compose migrate service.
docker compose --env-file infra/.env -f infra/compose.backend.yml up --build -d --wait
```

| Service | Local address |
| --- | --- |
| API readiness | http://localhost:4000/api/v1/health/ready |
| Swagger API documentation | http://localhost:4000/api/docs |
| Mailpit test inbox | http://localhost:8025 |
| PostgreSQL | `127.0.0.1:55432` |
| Redis | `127.0.0.1:56379` |
| Local S3-compatible storage | `127.0.0.1:59090` |

Configure `WEB_ORIGIN` to match the frontend's actual origin before testing authenticated browser requests. AI and external communication/payment providers need their own opt-in configuration. See the [detailed backend setup guide](docs/backend/README.md).

<details>
<summary><b>💻 Run the Node API on the host instead of in Docker</b></summary>

From the repository root, with no containerized API/worker already running:

```bash
node backend/scripts/setup-env.mjs
docker compose --env-file infra/.env -f infra/compose.backend.yml up -d postgres redis mailpit storage
cd backend
npm ci
npm run db:generate
set -a
. ./.env
set +a
npm run db:migrate
npm run dev:api
```

In another terminal, enter `backend/`, load the same `.env` file and run `npm run dev:worker`. These commands use a POSIX-compatible shell.

</details>

## 🛠️ Command Reference

Run Node commands from **`backend/`**. Runtime commands require the appropriate environment configuration.

| Command | Action |
| --- | --- |
| `npm ci` | Install locked Node dependencies |
| `npm run db:generate` | Generate Prisma client and migration fingerprint |
| `npm run db:migrate` | Apply pending migrations to the configured database |
| `npm run dev:api` | Start API development watcher |
| `npm run dev:worker` | Start worker development watcher |
| `npm run typecheck` | Check TypeScript types |
| `npm run build` | Compile TypeScript into `dist/` |
| `npm test` | Build and run Node unit tests |
| `npm run test:integration` | Build and run integration tests against configured services |
| `npm run contracts` | Regenerate OpenAPI and frontend transport types |
| `npm run start:api` | Run the compiled API |
| `npm run start:worker` | Run the compiled worker |

## 🧪 Test Suite

### Node checks and contracts

```bash
cd backend
npm ci
npm run db:generate
npm run typecheck
npm test
npm run contracts
```

### Isolated integration services

From the repository root:

```bash
sh backend/scripts/check-integration.sh
```

The script starts dedicated test PostgreSQL, Redis, storage and mail services, generates Prisma, applies migrations twice, runs integration tests and verifies PostgreSQL backup/restore. It leaves test services running for inspection. Stop them afterward with:

```bash
docker compose -f infra/compose.test.yml down
```

### Python AI checks

```bash
cd backend/ai
uv sync --frozen
uv run --frozen pytest -q
```

[GitHub Actions](https://github.com/fusion5-labs/fusion5-backend-stagelink/actions/workflows/backend.yml) runs separate Node and Python jobs, including Docker builds. The Node job also checks that regenerated contracts are committed and validates Compose configuration.

## 🐳 Docker Deployment

For local development, use the Compose setup above. Inspect or stop the stack from the repository root:

```bash
docker compose --env-file infra/.env -f infra/compose.backend.yml ps
docker compose --env-file infra/.env -f infra/compose.backend.yml logs --tail=100 api worker
docker compose --env-file infra/.env -f infra/compose.backend.yml down
```

The local stack uses development credentials and test infrastructure. For hosted configuration, TLS, private storage and operational checks, follow the [hosting guide](docs/backend/HOSTING.md).

## 📚 Academic Context

| Detail | Project context |
| --- | --- |
| Institution | Faculty of Information Technology, University of Moratuwa |
| Course | IN2901 — Software Development Project (2026) |
| Degree | BSc (Hons) in Information Technology |
| Group | Fusion-5 · Group 6 |
| Industry partner | 99x |
| Supervisor | Mr. P K K N S Jayathilake |

Academic details are shared with the [frontend README](https://github.com/fusion5-labs/fusion5-frontend-stagelink).

### 📖 Documentation & References

- [Backend setup and API guide](docs/backend/README.md)
- [Foundation architecture decisions](docs/backend/ADR-001-foundation.md)
- [Account security decisions](docs/backend/ADR-002-accounts.md)
- [Profile decisions](docs/backend/ADR-003-profiles.md)
- [Media decisions](docs/backend/ADR-004-media.md)
- [Implementation plan](docs/backend/StageLink-Backend-Implementation-Plan.md)
- [Completion backlog](docs/backend/StageLink-Completion-Backlog.md)
- [NestJS documentation](https://docs.nestjs.com/) · [Prisma documentation](https://www.prisma.io/docs) · [FastAPI documentation](https://fastapi.tiangolo.com/)

## 🤝 Contribution Workflow

Create a feature branch from the latest integrated `main`, make scoped changes and open a pull request. Preserve applied migrations and add new migrations for schema changes. Regenerate contracts after API route or schema changes, then run the relevant checks.

Member overlays can contain older cumulative shared snapshots. Merge their intended changes into the current application and schema rather than replacing newer integrated files. Follow [AGENTS.md](AGENTS.md), including the Figma handoff requirement when changing StageLink UI screens or interactions.

## 📄 License & Attribution

Developed by **Team Fusion-5** for the University of Moratuwa software development project. This README follows the companion frontend README's presentation structure, adapted to backend services and workflows.

No standalone license file is included in this checkout. Confirm redistribution and reuse permissions with the project maintainers; third-party dependencies retain their respective licenses.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b0f19,30:171d32,70:27214e,100:0b0f19&height=100&section=footer&text=StageLink%20%7C%20Team%20Fusion-5&fontSize=22&fontColor=e2e8f0&fontAlignY=68" width="100%" alt="StageLink — Team Fusion-5"/>

</div>
