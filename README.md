# Online Storefront Solution

Graduate capstone project – IT599: Master's Capstone in Information Technology (Purdue University Global).

This repository contains:

- The **production-grade code skeleton** for an Online Storefront Solution.
- All **capstone deliverables** (proposal, implementation plan, risk plan, presentation, transcript, etc.).
- Infrastructure/configuration scaffolding for local development and future deployment.

---

## 1. Project Overview

The **Online Storefront Solution** is a multi-tenant platform that allows creators and small businesses to quickly launch professional storefronts without deep technical skills.

### Core capabilities

- **Customizable storefronts** with templates and brandable themes.
- **Digital product listings** (and extensible to physical products).
- **Unique storefront URLs** per merchant, with support for mapping to custom domains.
- **Embedded storefront widgets** for existing websites.
- **AI-powered product descriptions** to accelerate listing creation and improve consistency.
- **Analytics dashboard** for sales, traffic, and customer behavior.
- **Mobile-first checkout** to support high mobile conversion rates.
- **Secure admin section** for product management, order tracking, and basic customer management.

Non-functional priorities:

- Security and privacy of customer and merchant data.
- High availability and scalability as merchants grow.
- Straightforward observability and error tracking.
- Cloud-friendly architecture.

---

## 2. Repository Layout

```text
docs/        # All capstone unit deliverables and supporting docs
backend/     # FastAPI-based backend service (API, auth, business logic)
frontend/    # React + TypeScript storefront builder and customer UI
infra/       # Docker, Nginx, and deployment-related configuration
.github/     # CI workflows (linting, tests)
```

### docs/

- `docs/capstone/unit1_project_proposal` – Initial problem statement and proposed solution.
- `docs/capstone/unit2_project_plan` – Initial implementation / project plan.
- `docs/capstone/unit3_project_plan_updated` – Updated implementation plan and refined scope.
- `docs/capstone/unit4_testing_and_results` – (Placeholder) Testing strategy, results, and analysis.
- `docs/capstone/unit5_final_report` – (Placeholder) Final written report.
- `docs/capstone/unit6_presentation` – Slide deck, transcript, and FAQs.

---

## 3. Technology Stack (Suggested)

- **Backend**: Python, FastAPI, SQLAlchemy, PostgreSQL, JWT auth.
- **Frontend**: React, TypeScript, Vite, React Router.
- **Infra**: Docker, docker-compose, Nginx reverse proxy.

You can swap technologies as needed; the repository structure is stack-agnostic.

---

## 4. Local Development

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & docker-compose (optional but recommended)

### Backend (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
uvicorn app.main:app --reload
```

API will be available at: http://localhost:8000

Health check:

```bash
curl http://localhost:8000/health
```

### Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Frontend will be available at: http://localhost:5173 (or as printed in the console).

---

## 5. Docker-based Setup

```bash
cd infra
docker-compose up --build
```

- Backend: http://localhost:8000
- Frontend: http://localhost:3000 (or as configured in docker-compose.yml)
- Nginx (optional): http://localhost/

---

## 6. Mapping to Capstone Units

For grading and traceability:

- **Unit 1** – Problem statement & high-level solution → `docs/capstone/unit1_project_proposal`
- **Unit 2** – Initial implementation plan & cost estimates → `docs/capstone/unit2_project_plan`
- **Unit 3** – Updated project schedule, risk plan → `docs/capstone/unit3_project_plan_updated`
- **Unit 4** – Testing plans, prototype results → `docs/capstone/unit4_testing_and_results`
- **Unit 5** – Final written report → `docs/capstone/unit5_final_report`
- **Unit 6** – Final presentation & transcript → `docs/capstone/unit6_presentation`

Each unit folder keeps both the original Word/PPTX and, optionally, a Markdown summary that ties into this repository.

---

## 7. Next Steps

1. Move all existing IT599 files from your ZIP into `docs/capstone/**`.
2. Initialize the backend & frontend codebases (see `/backend` and `/frontend` READMEs).
3. Commit everything and push to GitHub.

