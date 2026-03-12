# 🏗️ SDLC CrewAI Enterprise Pipeline

> An enterprise-grade, AI-powered **Software Development Life Cycle (SDLC)** automation pipeline built with [CrewAI](https://crewai.com) and [Anthropic Claude](https://anthropic.com). Transform a plain-text requirements file into a complete set of professional SDLC artifacts — user stories, architecture diagrams, database schemas, frontend/backend code, test strategies, security audits, DevOps pipelines, and full technical documentation — all driven by a coordinated team of **19 specialized AI agents**.

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Pipeline Architecture](#-pipeline-architecture)
- [Agent Descriptions](#-agent-descriptions)
- [Technology Stack Options](#%EF%B8%8F-technology-stack-options)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#%EF%B8%8F-installation--setup)
  - [macOS / Linux](#macos--linux)
  - [Windows](#windows)
- [Configuration Reference](#-configuration-reference)
- [Running the Pipeline](#-running-the-pipeline)
- [Input Format](#-input-format)
- [Output Artifacts](#-output-artifacts)
- [Scaffold Tool — Code Extraction](#-scaffold-tool--code-extraction)
- [Jira Integration](#-jira-integration)
- [Testing the Pipeline](#-testing-the-pipeline)
- [Running the API & Testing with Swagger](#-running-the-api--testing-with-swagger)
- [Troubleshooting](#-troubleshooting)
- [Architecture Deep Dive](#-architecture-deep-dive)
- [Rerunning the Pipeline](#-rerunning-the-pipeline-clean-slate)
- [License](#-license)

---

## 🚀 Overview

The SDLC CrewAI Pipeline eliminates the repetitive, time-consuming work of generating foundational software artifacts. Feed it a requirements document — even as simple as a few bullet points — and it orchestrates 19 AI agents sequentially, each one a domain expert, to produce production-ready deliverables for every phase of your software development lifecycle.

### What It Does

```
requirements.txt  ──►  19 AI Agents  ──►  Complete SDLC Artifact Suite
```

- Converts raw requirements into **Jira-ready user stories** (CSV format)
- Expands functional stories into **technical stories with Gherkin BDD scenarios**
- Imports or simulates import of stories directly into **Jira**
- Generates a **high-level system architecture** with C4 model diagrams
- Produces **database DDL scripts** tailored to your chosen RDBMS
- Creates **frontend component architecture** for React or Angular
- Generates **backend Domain layer** (entities, value objects, enums, base interfaces)
- Generates **backend Application layer** (DTOs, service interfaces, repository interfaces, full business logic)
- Generates **backend Infrastructure layer** (DbContext, EF configurations, repository implementations, JWT/email/payment services)
- Generates **backend API layer** (controllers, middleware, DI wiring, Program.cs, appsettings, Swagger)
- Maps all **integration points** with API contracts and sequence diagrams
- Produces a **comprehensive test strategy** with unit, integration, and E2E tests
- Performs **OWASP Top 10 security analysis** with remediation guidance
- Creates a **performance engineering guide** with caching and scaling strategies
- Delivers a **code review report** with SOLID principle analysis
- Provides a **bug fix report** with root cause analysis
- Generates a **refactoring guide** with design pattern applications
- Produces **CI/CD pipeline configs**, Dockerfiles, and Kubernetes manifests
- Creates complete **technical documentation** — API docs, runbooks, ADRs
- **Scaffolds all generated code** into a real project directory structure with `scaffold.py`

---

## 🔄 Pipeline Architecture

The pipeline executes 19 sequential phases. Each agent is isolated — a failure in one phase does not halt the rest.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    SDLC CrewAI Enterprise Pipeline                      │
│                                                                         │
│  INPUT: requirements.txt                                                │
│       │                                                                 │
│       ▼                                                                 │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  PHASE 1  │  Requirements Agent  │  requirements.csv            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 2  │  User Story Agent    │  technical_stories.md        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 3  │  Jira Agent          │  jira_import_report.md       │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 4  │  Architecture Agent  │  high_level_architecture.md  │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 5  │  Database Agent      │  database_design.sql         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 6  │  Frontend Agent      │  frontend_architecture.md    │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 7a │  Backend Domain Agent│  backend_domain.md           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 7b │  Backend App Agent   │  backend_application.md      │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 7c │  Backend Infra Agent │  backend_infrastructure.md   │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 7d │  Backend API Agent   │  backend_api_layer.md        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 8  │  Integration Agent   │  integration_design.md       │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 9  │  Test Agent          │  test_strategy.md            │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 10 │  Security Agent      │  security_guide.md           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 11 │  Performance Agent   │  performance_guide.md        │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 12 │  Code Review Agent   │  code_review_report.md       │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 13 │  Bug Fix Agent       │  bug_fix_report.md           │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 14 │  Refactor Agent      │  refactor_report.md          │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 15 │  DevOps Agent        │  devops_guide.md             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │  PHASE 16 │  Documentation Agent │  technical_documentation.md  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│       │                                                                 │
│       ▼                                                                 │
│  OUTPUT: outputs/ + reports/ + pipeline_execution_report.md             │
│       │                                                                 │
│       ▼                                                                 │
│  scaffold.py  ──►  generated/  (real project files on disk)            │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🤖 Agent Descriptions

| # | Agent | Role | Key Deliverables |
|---|-------|------|-----------------|
| 1 | **Requirements Agent** | Senior Business Analyst | Jira-compatible CSV with epics, user stories, story points, priorities, acceptance criteria |
| 2 | **User Story Agent** | Scrum Master & Technical Lead | Technical stories with Gherkin BDD (Given/When/Then), API needs, DB changes, DoD checklist |
| 3 | **Jira Agent** | Jira Administrator | Real Jira import via REST API or detailed offline import manifest |
| 4 | **Architecture Agent** | Chief Software Architect | C4 model diagrams, component architecture, data flows, ADRs, non-functional requirements |
| 5 | **Database Agent** | Senior Database Architect | ERD, DDL scripts, indexes, stored procedures, views, migration scripts, seed data |
| 6 | **Frontend Agent** | Senior Frontend Architect | Component hierarchy, state management, routing, API service layer, responsive/accessible UI |
| 7a | **Backend Domain Agent** | Senior Backend Domain Layer Architect | Domain entities, value objects, enums, base entity, domain exceptions, IRepository base interface |
| 7b | **Backend Application Agent** | Senior Backend Application Layer Architect | All DTOs (request/response), repository interfaces, service interfaces, full service implementations with business logic, mapping profiles |
| 7c | **Backend Infrastructure Agent** | Senior Backend Infrastructure Layer Architect | DbContext, EF entity configurations, all repository implementations, JWT/email/payment service implementations, DI extension method |
| 7d | **Backend API Layer Agent** | Senior Backend API Layer Architect | All controllers with full CRUD, auth controller, exception middleware, JWT middleware, Program.cs with full DI wiring, appsettings.json, Swagger |
| 8 | **Integration Agent** | Integration Architect | API contracts, auth token flows, retry strategies, rate limiting, CORS, third-party integrations |
| 9 | **Test Agent** | QA Lead & Test Architect | Unit, integration, E2E, performance, security test cases; CI/CD test pipeline config |
| 10 | **Security Agent** | CISO | OWASP Top 10 analysis, RBAC design, encryption strategy, security headers, compliance checklist |
| 11 | **Performance Agent** | Performance Engineering Lead | Caching strategy, DB query optimization, load testing scripts, monitoring setup, SLAs |
| 12 | **Code Review Agent** | Principal Software Engineer | SOLID principles review, design patterns, DRY violations, naming, error handling quality score |
| 13 | **Bug Fix Agent** | Senior Software Engineer | Root cause analysis, fixed code, regression tests, before/after comparisons |
| 14 | **Refactor Agent** | Refactoring Specialist | Pattern applications, complexity reduction, cohesion/coupling improvements |
| 15 | **DevOps Agent** | DevOps Architect | Dockerfiles, docker-compose, Kubernetes manifests, Helm charts, Terraform IaC, CI/CD pipelines |
| 16 | **Documentation Agent** | Technical Documentation Lead | README, API docs, ADRs, developer setup guide, deployment guide, operations runbook |

---

## ⚙️ Technology Stack Options

All options are configured via the `.env` file — no code changes required.

### Database (`DATABASE_TYPE`)

| Value | Platform | Notes |
|-------|----------|-------|
| `postgresql` | PostgreSQL | Default. Recommended for most projects |
| `sqlserver` | Microsoft SQL Server | Enterprise Windows environments |
| `oracle` | Oracle Database | Large enterprise / legacy systems |

### Frontend (`FRONTEND_TYPE`)

| Value | Framework | Notes |
|-------|-----------|-------|
| `react` | React.js | Default. Component-based SPA with hooks |
| `angular` | Angular | Full-featured MVC framework, TypeScript-first |

### Backend (`BACKEND_TYPE`)

| Value | Technology | Notes |
|-------|------------|-------|
| `python` | Python / FastAPI | Default. Lightweight, async-ready |
| `dotnet` | C# .NET Core | Microsoft ecosystem, strong typing |
| `java` | Java / Spring Boot | Enterprise Java, mature ecosystem |
| `nodejs` | Node.js / NestJS | JavaScript full-stack, high concurrency |

---

## 📁 Project Structure

```
sdlc_crewai/
│
├── main.py                        # ◄ CLI entry point — start here
├── scaffold.py                    # ◄ Code extraction tool — run after pipeline
├── requirements.txt               # Python package dependencies
├── setup.py                       # Package installation config
├── .env.example                   # Environment variable template
├── .env                           # Your local config (create from example)
├── .gitignore
├── README.md
│
├── agents/
│   ├── __init__.py
│   └── agent_factory.py           # Factory: creates all 19 CrewAI agents
│
├── crews/
│   ├── __init__.py
│   ├── sdlc_crew.py               # Main orchestrator — runs all 19 phases
│   └── task_factory.py            # Factory: creates tasks from YAML config
│
├── config/
│   ├── agents.yaml                # Agent personas: role, goal, backstory
│   └── tasks.yaml                 # Task prompts, descriptions, output files
│
├── models/
│   ├── __init__.py
│   └── base_models.py             # Pydantic models: PipelineConfig, AgentResult, etc.
│
├── tools/
│   ├── __init__.py
│   ├── jira_tool.py               # Jira REST API tool (with offline fallback)
│   └── file_tools.py              # FileReadTool, FileWriteTool for agents
│
├── utils/
│   ├── __init__.py
│   ├── logger.py                  # Loguru-based centralized logging
│   ├── config_loader.py           # .env loader, config validation
│   └── file_utils.py              # Directory creation, file I/O helpers
│
├── inputs/
│   └── requirements.txt           # ◄ Edit this with your project requirements
│
├── outputs/                       # Auto-created. All agent outputs land here.
│   ├── jira/
│   │   ├── requirements.csv
│   │   ├── technical_stories.md
│   │   └── jira_import_report.md
│   ├── architecture/
│   │   └── high_level_architecture.md
│   ├── database/
│   │   └── database_design.sql
│   ├── frontend/
│   │   └── frontend_architecture.md
│   ├── backend/
│   │   ├── backend_domain.md
│   │   ├── backend_application.md
│   │   ├── backend_infrastructure.md
│   │   └── backend_api_layer.md
│   ├── integration/
│   │   └── integration_design.md
│   ├── tests/
│   │   └── test_strategy.md
│   ├── security/
│   │   └── security_guide.md
│   ├── performance/
│   │   └── performance_guide.md
│   ├── devops/
│   │   └── devops_guide.md
│   └── documentation/
│       └── technical_documentation.md
│
├── reports/                       # Quality assurance reports
│   ├── code_review_report.md
│   ├── bug_fix_report.md
│   ├── refactor_report.md
│   └── pipeline_execution_report.md
│
├── generated/                     # Auto-created by scaffold.py
│   ├── frontend/                  # Real React/Angular project files
│   ├── backend/                   # Real API source files
│   ├── devops/                    # Real Dockerfiles, K8s manifests, CI configs
│   ├── tests/                     # Real test files
│   └── ...                        # One subdirectory per scaffolded document
│
└── logs/                          # Rotating log files (auto-created)
    ├── sdlc_pipeline_YYYY-MM-DD.log
    └── sdlc_errors_YYYY-MM-DD.log
```

---

## 📋 Prerequisites

| Requirement | Version | Notes |
|-------------|---------|-------|
| Python | 3.10+ | 3.11 or 3.12 recommended |
| pip | Latest | Upgrade with `python -m pip install --upgrade pip` |
| Anthropic API Key | — | Get one at [console.anthropic.com](https://console.anthropic.com) |
| Jira Account | — | Optional — enables live Jira import |

---

## 🛠️ Installation & Setup

### macOS / Linux

**Step 1 — Extract the project**

```bash
unzip sdlc_crewai.zip
cd sdlc_crewai
```

**Step 2 — Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

**Step 3 — Upgrade pip and install dependencies**

```bash
pip install --upgrade pip
pip install setuptools
pip install -r requirements.txt
```

**Step 4 — Configure environment**

```bash
cp .env.example .env
nano .env   # or open in any text editor
```

**Step 5 — Run**

```bash
python main.py --requirements inputs/requirements.txt
```

---

### Windows

> ⚠️ Windows requires a few extra steps due to platform-specific package restrictions.
> Follow these carefully in order.

**Step 1 — Extract the project**

Unzip `sdlc_crewai.zip` and open a terminal in the project folder:

```powershell
cd C:\study\sdlc_crewai
```

**Step 2 — Create a virtual environment**

```powershell
python -m venv venv
```

**Step 3 — Activate the virtual environment**

In **PowerShell:**
```powershell
venv\Scripts\Activate.ps1
```

> If you see *"execution of scripts is disabled on this system"*, run this first and then retry:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

In **Command Prompt (cmd.exe)** instead of PowerShell:
```cmd
venv\Scripts\activate.bat
```

✅ You should now see `(venv)` at the start of your prompt. Do not continue without this.

**Step 4 — Upgrade pip**

```powershell
python.exe -m pip install --upgrade pip
```

**Step 5 — Install setuptools**

> This must be done **before** installing the main requirements. CrewAI internally uses
> `pkg_resources` which belongs to `setuptools`. Without this step you will see:
> `ModuleNotFoundError: No module named 'pkg_resources'`

```powershell
pip install setuptools
```

**Step 6 — Install all dependencies**

```powershell
pip install -r requirements.txt
```

> **Note on dependency conflict warnings:** After installation you may see warnings like:
> ```
> embedchain 0.1.128 requires chromadb<0.6.0 ...
> opentelemetry-instrumentation requires opentelemetry-semantic-conventions==0.61b0 ...
> ```
> These are **safe to ignore**. They are internal version mismatches within optional
> sub-packages of CrewAI that are not used by this pipeline. As long as you see
> `Successfully installed crewai-...` at the end, the installation is complete.

**Step 7 — Configure environment**

```powershell
copy .env.example .env
notepad .env
```

Set at minimum:

```env
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
DATABASE_TYPE=postgresql
FRONTEND_TYPE=react
BACKEND_TYPE=python
```

**Step 8 — Run the pipeline**

```powershell
python main.py --requirements inputs/requirements.txt
```

---

## 🔧 Configuration Reference

All settings live in your `.env` file:

```env
# ── Anthropic ──────────────────────────────────────────
ANTHROPIC_API_KEY=sk-ant-...          # Required. Your Anthropic API key.
CLAUDE_MODEL=claude-sonnet-4-20250514 # Optional. Model to use.

# ── Technology Stack ───────────────────────────────────
DATABASE_TYPE=postgresql              # postgresql | sqlserver | oracle
FRONTEND_TYPE=react                   # react | angular
BACKEND_TYPE=python                   # python | dotnet | java | nodejs

# ── Jira Integration (Optional) ────────────────────────
JIRA_URL=https://your-org.atlassian.net
JIRA_USERNAME=your@email.com
JIRA_API_TOKEN=your_token_here
JIRA_PROJECT_KEY=SDLC

# ── Output Settings ────────────────────────────────────
OUTPUT_DIR=outputs                    # Directory for generated artifacts
REPORTS_DIR=reports                   # Directory for QA reports

# ── Pipeline Behavior ──────────────────────────────────
VERBOSE=true                          # Show detailed agent output
LOG_LEVEL=INFO                        # DEBUG | INFO | WARNING | ERROR
MAX_ITERATIONS=10                     # Max reasoning iterations per agent
                                      # ⚠️  Do NOT set below 10 — low values
                                      #    (e.g. 3) cause agents to truncate
                                      #    output and skip generating files.
```

---

## 🎯 Running the Pipeline

### Run the Full Pipeline

```powershell
python main.py --requirements inputs/requirements.txt
```

Expect roughly 30–90 minutes for a full run depending on requirements complexity.

### Run a Single Phase

```powershell
python main.py --requirements inputs/requirements.txt --phase architecture
python main.py --requirements inputs/requirements.txt --phase database
python main.py --requirements inputs/requirements.txt --phase backend_domain
python main.py --requirements inputs/requirements.txt --phase backend_application
python main.py --requirements inputs/requirements.txt --phase backend_infrastructure
python main.py --requirements inputs/requirements.txt --phase backend_api_layer
python main.py --requirements inputs/requirements.txt --phase security
```

**All available phase names:**

```
requirements    user_stories    jira            architecture
database        frontend        backend_domain  backend_application
backend_infrastructure          backend_api_layer
integration     testing         security        performance
code_review     bug_fix         refactor        devops
documentation
```

### All CLI Options

```
Options:
  --requirements, -r   Path to requirements text file (default: inputs/requirements.txt)
  --phase, -p          Which phase to run (default: all)
  --env, -e            Path to environment file (default: .env)
  --output-dir, -o     Output directory (default: outputs)
  --verbose, -v        Enable verbose agent output
  --log-level          DEBUG | INFO | WARNING | ERROR (default: INFO)
  -h, --help           Show this help message
```

### Example Commands

```powershell
# Full pipeline with verbose output
python main.py -r inputs/requirements.txt -v

# Single phase with debug logging
python main.py -r inputs/requirements.txt --phase database --log-level DEBUG

# Use a production env file
python main.py -r inputs/requirements.txt --env .env.production

# Custom requirements file
python main.py -r docs\my-project-requirements.txt --output-dir my-project\outputs
```

---

## 📄 Input Format

The requirements file (`inputs/requirements.txt`) accepts plain English.

### Minimal Input

```
Build a task management app.
Users can create, edit, and delete tasks.
Tasks have titles, descriptions, due dates, and priority levels.
```

### Richer Input (Recommended)

```
Build an online bookstore.

Users should be able to:
- Register with email and password
- Login and logout securely
- Search books by title, author, ISBN, or genre
- Add books to a shopping cart
- Complete purchase with credit card or PayPal
- View and download order history
- Write and submit book reviews (1–5 star rating)
- Maintain a wishlist of saved books

Admin users should be able to:
- Add, update, and remove book listings
- Manage inventory and stock levels
- Apply discount codes and promotional pricing
- View sales analytics and reports

Non-functional requirements:
- Support 10,000 concurrent users
- Page load times under 2 seconds
- 99.9% uptime SLA
- PCI-DSS compliant payment processing
```

The richer the input, the more detailed and accurate the outputs will be.

---

## 📊 Output Artifacts

| Location | File | Description |
|----------|------|-------------|
| `outputs/jira/` | `requirements.csv` | User stories with epics, priorities, story points, sprints — Jira-import ready |
| `outputs/jira/` | `technical_stories.md` | Gherkin BDD scenarios, API requirements, DB changes, Definition of Done |
| `outputs/jira/` | `jira_import_report.md` | Live Jira import results or offline import manifest |
| `outputs/architecture/` | `high_level_architecture.md` | C4 diagrams, data flows, ADRs, technology decisions |
| `outputs/database/` | `database_design.sql` | Full DDL, ERD, indexes, stored procedures, migrations, seed data |
| `outputs/frontend/` | `frontend_architecture.md` | Component hierarchy, state management, routing, API service layer |
| `outputs/backend/` | `backend_domain.md` | Domain entities, value objects, enums, base entity, domain exceptions, IRepository base |
| `outputs/backend/` | `backend_application.md` | All DTOs, repository interfaces, service interfaces, full service implementations |
| `outputs/backend/` | `backend_infrastructure.md` | DbContext, EF configurations, all repository implementations, JWT/email/payment services |
| `outputs/backend/` | `backend_api_layer.md` | All controllers, auth controller, middleware, Program.cs, appsettings.json, Swagger |
| `outputs/integration/` | `integration_design.md` | API contracts, sequence diagrams, retry strategies, CORS config |
| `outputs/tests/` | `test_strategy.md` | Unit/integration/E2E test examples, coverage targets, CI pipeline |
| `outputs/security/` | `security_guide.md` | OWASP Top 10 matrix, RBAC design, encryption, security headers |
| `outputs/performance/` | `performance_guide.md` | Caching strategy, load testing scripts, monitoring, auto-scaling |
| `outputs/devops/` | `devops_guide.md` | Dockerfiles, docker-compose, Kubernetes manifests, Terraform IaC |
| `outputs/documentation/` | `technical_documentation.md` | API docs, setup guide, deployment guide, operations runbook |
| `reports/` | `code_review_report.md` | SOLID analysis, design patterns, quality scorecard |
| `reports/` | `bug_fix_report.md` | Root cause analysis, fixed code, regression test recommendations |
| `reports/` | `refactor_report.md` | Pattern applications, before/after comparisons, complexity metrics |
| `reports/` | `pipeline_execution_report.md` | Agent statuses, execution times, full output index |

---

## 🔨 Scaffold Tool — Code Extraction

The pipeline agents produce rich markdown documents (e.g. `frontend_architecture.md`) that contain **real, working code** embedded inside code blocks. The **Scaffold Tool** (`scaffold.py`) extracts all those code blocks and writes them to disk as actual files, recreating the full project directory structure.

### How It Works

```
outputs/frontend/frontend_architecture.md
  └─ contains ──► ```jsx  // src/components/Button/Button.jsx
                           import React from 'react'; ...
                  ```css  /* src/styles/globals.css */
                           :root { ... }

scaffold.py parses these blocks and writes:

generated/frontend/
  └── src/
      ├── components/
      │   └── Button/
      │       ├── Button.jsx      ← real file
      │       └── Button.css      ← real file
      └── styles/
          └── globals.css         ← real file
```

The tool understands every comment style the agents use:

| Comment style | Example first line | Languages |
|---|---|---|
| `// path` | `// src/store/authSlice.js` | JS, TS, Java, C# |
| `/* path */` | `/* src/styles/globals.css */` | CSS, SCSS |
| `# path` | `# app/services/auth.py` | Python, Shell, YAML |
| `-- path` | `-- database/schema.sql` | SQL |
| `<!-- path -->` | `<!-- public/index.html -->` | HTML |
| bare name | `Dockerfile` | Docker |

### Important: MAX_ITERATIONS Setting

> ⚠️ **Do not set `MAX_ITERATIONS` below `10` in your `.env` file.**
>
> With a low value like `3`, agents are forced to stop reasoning early and return
> truncated output — resulting in incomplete markdown files with missing code blocks.
> This means `scaffold.py` will extract fewer files than expected.
>
> **Recommended setting:** `MAX_ITERATIONS=10` (default) or `MAX_ITERATIONS=15`
> for complex requirements documents.

### Scaffold Commands

**Scaffold a single document** — most common workflow:

```powershell
# Frontend → real React/Angular files
python scaffold.py --input outputs/frontend/frontend_architecture.md --output generated/frontend/

# Backend → real API source files (run all four layers)
python scaffold.py --input outputs/backend/backend_domain.md         --output generated/backend/
python scaffold.py --input outputs/backend/backend_application.md    --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_infrastructure.md --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_api_layer.md      --output generated/backend/ --overwrite

# DevOps → Dockerfiles, Kubernetes manifests, CI/CD configs
python scaffold.py --input outputs/devops/devops_guide.md --output generated/devops/

# Tests → real test files
python scaffold.py --input outputs/tests/test_strategy.md --output generated/tests/
```

**Scaffold ALL pipeline outputs at once:**

```powershell
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

**Preview without writing anything (dry run):**

```powershell
python scaffold.py --input outputs/frontend/frontend_architecture.md --output generated/ --dry-run
```

**Overwrite existing files:**

```powershell
python scaffold.py --all --outputs-dir outputs/ --output generated/ --overwrite
```

**Save a JSON report of all files created:**

```powershell
python scaffold.py --all --outputs-dir outputs/ --output generated/ --report scaffold_report.json
```

### All Scaffold CLI Options

```
Options:
  --input,  -i      Path to a single pipeline .md file to scaffold
  --all,    -a      Process all pipeline markdown files under --outputs-dir
  --outputs-dir     Root outputs/ directory (used with --all). Default: outputs/
  --output, -o      Directory to write scaffolded files into. Default: generated/
  --overwrite       Overwrite existing files (default: skip existing)
  --dry-run         Preview what would be created without writing anything
  --report          Save a JSON scaffold report to this file path
  --no-color        Disable coloured console output (useful on some terminals)
  -h, --help        Show help message
```

### Recommended Workflow

```
Step 1 — Run the pipeline
  python main.py --requirements inputs/requirements.txt

Step 2 — Scaffold all generated code into real files
  python scaffold.py --all --outputs-dir outputs/ --output generated/

Step 3 — Review your generated project
  generated/
  ├── frontend/   ← ready-to-run React project files
  ├── backend/    ← ready-to-run API source files
  ├── devops/     ← Dockerfiles, K8s manifests, CI/CD configs
  └── tests/      ← test files matching your backend/frontend
```

### What Gets Scaffolded Per Document

| Pipeline Document | Typical Scaffolded Files |
|---|---|
| `frontend_architecture.md` | `.jsx`, `.tsx`, `.css`, `.js` components, hooks, services, store slices |
| `backend_domain.md` | Domain entities, value objects, enums, base entity class, domain exceptions |
| `backend_application.md` | All DTOs, repository interfaces, service interfaces, full service implementations, mapping profiles |
| `backend_infrastructure.md` | DbContext, EF entity configurations, all repository implementations, JWT/email/payment services |
| `backend_api_layer.md` | All controllers, middleware, Program.cs, appsettings.json, Swagger config |
| `devops_guide.md` | `Dockerfile`, `docker-compose.yml`, `.github/workflows/*.yml`, `k8s/*.yaml`, `*.tf` |
| `test_strategy.md` | `*.test.js`, `*_test.py`, `*.spec.ts`, test fixtures, conftest files |
| `security_guide.md` | Security config snippets, middleware files, policy files |
| `database_design.sql` | Passed through directly as `.sql` — no extraction needed |

---

## 🔗 Jira Integration

### Enabling Live Jira Import

1. Generate a Jira API token at [Atlassian Account Settings](https://id.atlassian.com/manage-profile/security/api-tokens)
2. Add to `.env`:

```env
JIRA_URL=https://your-org.atlassian.net
JIRA_USERNAME=your.email@company.com
JIRA_API_TOKEN=ATATT3xFfGF0...your-token
JIRA_PROJECT_KEY=BOOK
```

### Offline Mode (Default)

When Jira credentials are not configured, the Jira Agent automatically runs in **offline mode** — generating a detailed `jira_import_report.md` showing exactly what would be created in Jira, with all field mappings. You can then import manually using the CSV or configure credentials to enable live import.

---

## 🧪 Testing the Pipeline

### Step 1 — Validate Setup (no API calls)

```powershell
python -c "from utils.config_loader import load_environment; from models.base_models import PipelineConfig; print('Setup OK')"
```

### Step 2 — Quick single-phase test

```powershell
python main.py --requirements inputs/requirements.txt --phase requirements
```

Expected: `outputs\jira\requirements.csv` created within 1–3 minutes.

### Step 3 — Verify output

```powershell
type outputs\jira\requirements.csv
```

### Step 4 — Full pipeline

```powershell
python main.py --requirements inputs/requirements.txt --verbose
```

### Step 5 — Review execution report

```powershell
type reports\pipeline_execution_report.md
```

### Step 6 — Scaffold code into real files

```powershell
# Single document
python scaffold.py --input outputs/frontend/frontend_architecture.md --output generated/frontend/

# All documents at once
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

Check the results:

```powershell
# List all scaffolded files
dir generated\ /s /b

# Verify a specific file was created correctly
type generated\frontend\src\components\common\Button\Button.jsx
```

---

## 🚀 Running the API & Testing with Swagger

After scaffolding the backend, follow these steps to get the API running and test it through the built-in Swagger UI.

### What's Already Set Up

The generated `Program.cs` includes full Swagger integration with:
- OpenAPI/Swagger UI at `/swagger`
- JWT Bearer authentication support — paste your token directly in the Swagger UI
- SQL Server LocalDB connection string (works out of the box on Windows with Visual Studio)
- Serilog structured logging to console and rolling daily log files

---

### Step 1 — Initialize the Solution

Run these once from `generated\backend\` to create the `.sln` file and wire up all project references:

```powershell
cd generated\backend

dotnet new sln -n BookstoreAPI

dotnet sln add BookstoreAPI.Domain\BookstoreAPI.Domain.csproj
dotnet sln add BookstoreAPI.Application\BookstoreAPI.Application.csproj
dotnet sln add BookstoreAPI.Infrastructure\BookstoreAPI.Infrastructure.csproj
dotnet sln add BookstoreAPI.API\BookstoreAPI.API.csproj
```

---

### Step 2 — Create and Apply the Database Migration

```powershell
# Install EF Core tools globally (once per machine)
dotnet tool install --global dotnet-ef

# Create the initial migration
dotnet ef migrations add InitialCreate --project BookstoreAPI.Infrastructure --startup-project BookstoreAPI.API

# Apply migration — creates BookstoreDB_Dev in SQL Server LocalDB
dotnet ef database update --project BookstoreAPI.Infrastructure --startup-project BookstoreAPI.API
```

---

### Step 3 — Update appsettings.json

Open `BookstoreAPI.API\appsettings.json` and replace the placeholder JWT secret with a real value (minimum 32 characters):

```json
"JwtSettings": {
  "SecretKey": "my-actual-secret-key-minimum-32-characters-long!",
  "Issuer": "BookstoreAPI",
  "Audience": "BookstoreAPI",
  "ExpirationInMinutes": 60,
  "RefreshTokenExpirationInDays": 7
}
```

> The connection string defaults to SQL Server LocalDB: `Server=(localdb)\mssqllocaldb;Database=BookstoreDB_Dev`
> This works out of the box if you have Visual Studio installed. For SQL Server Express or a full instance,
> update the `DefaultConnection` string accordingly.

---

### Step 4 — Run the API

```powershell
cd BookstoreAPI.API
dotnet run
```

You will see output like:

```
info: Microsoft.Hosting.Lifetime[14]
      Now listening on: http://localhost:5000
      Now listening on: https://localhost:5001
```

---

### Step 5 — Open Swagger UI

Navigate to:

```
https://localhost:5001/swagger
```

You will see all controllers listed:

| Controller | Endpoints |
|------------|-----------|
| **Auth** | `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/refresh` |
| **Books** | Full CRUD + search + pagination |
| **Cart** | Get, add item, update item, remove item, clear |
| **Orders** | Create, list, get by ID, cancel |

---

### Step 6 — Test with Swagger (JWT Flow)

**1. Register a user** — expand `POST /api/auth/register`, click **Try it out**, and send:

```json
{
  "firstName": "John",
  "lastName": "Doe",
  "email": "john@example.com",
  "password": "Password123!"
}
```

**2. Login** — call `POST /api/auth/login`:

```json
{
  "email": "john@example.com",
  "password": "Password123!"
}
```

Copy the `token` value from the response.

**3. Authorize** — click the **Authorize** button (🔒) at the top right of the Swagger UI and enter:

```
Bearer eyJhbGciOiJIUzI1NiIs...your-token-here
```

**4. Call protected endpoints** — all subsequent requests in Swagger will include your JWT automatically. Try `GET /api/books`, `POST /api/cart`, `POST /api/orders`, etc.

---

### API Troubleshooting

| Issue | Fix |
|-------|-----|
| `No connection could be made to SQL Server` | Run `sqllocaldb start` in PowerShell, or open SQL Server Object Explorer in Visual Studio to start the LocalDB instance |
| `No migrations found` | Make sure you ran `dotnet ef migrations add InitialCreate` before `database update` |
| `401 Unauthorized` on protected endpoints | Token is missing or expired — log in again via `/api/auth/login` and re-authorize in Swagger |
| `Could not load file or assembly` | Run `dotnet restore` from the solution root |
| Port already in use | Change the port in `BookstoreAPI.API\Properties\launchSettings.json` |
| SSL certificate error in browser | Run `dotnet dev-certs https --trust` once to trust the .NET development certificate |

---

## 🔧 Troubleshooting

### `ModuleNotFoundError: No module named 'pkg_resources'`

**Cause:** `setuptools` is not installed in the virtual environment.

**Fix:**
```powershell
pip install setuptools
pip install -r requirements.txt
```

> This is the most common Windows setup issue. Always install `setuptools` before
> running `pip install -r requirements.txt`.

---

### `uvloop does not support Windows`

**Cause:** An older pinned version of `crewai` or `litellm` pulls in `uvloop`, which cannot build on Windows.

**Fix:** Use the `requirements.txt` provided with this project — it already avoids this. If you see it, make sure you haven't accidentally used an older copy:
```powershell
pip install -r requirements.txt
```

---

### Dependency conflict warnings after install

You may see warnings like:
```
embedchain 0.1.128 requires chromadb<0.6.0 ...
opentelemetry-instrumentation requires opentelemetry-semantic-conventions==0.61b0 ...
rich 14.x.x is incompatible ...
```

**These are safe to ignore.** They involve optional sub-packages internal to CrewAI that are not used by this pipeline. The pipeline will run correctly as long as you see `Successfully installed crewai-...`.

---

### `ANTHROPIC_API_KEY is not configured`

**Cause:** The `.env` file is missing or still contains the placeholder value.

**Fix:**
```powershell
copy .env.example .env
notepad .env
# Set: ANTHROPIC_API_KEY=sk-ant-api03-...
```

---

### `Requirements file not found`

**Fix:**
```powershell
dir inputs\
python main.py -r path\to\your\requirements.txt
```

---

### PowerShell: *"scripts is disabled on this system"*

**Fix:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

---

### `(venv)` not showing after activation

**Cause:** Using `activate.bat` in PowerShell — that file only works in Command Prompt.

**Fix:**
```powershell
# In PowerShell — use this:
venv\Scripts\Activate.ps1

# In Command Prompt — use this:
venv\Scripts\activate.bat
```

---

### Agent fails or times out

- Check `logs\sdlc_errors_*.log` for the specific error message
- Run the failing phase individually:
  ```powershell
  python main.py -r inputs/requirements.txt --phase security
  ```
- Add `--log-level DEBUG` for full diagnostic output
- Some phases (architecture, backend) can take 3–8 minutes — this is normal

---

### Backend `Infrastructure` or `API` folders missing after scaffold

**Cause:** The backend agent hit Claude's **output token limit** before it could generate
all four Clean Architecture layers. `MAX_ITERATIONS` does not control this — it is a hard
cap on the length of a single model response. A full .NET / Java / Python backend is too
large to fit in one response.

**Fix:** The backend is now split into **four dedicated phases** — one per Clean Architecture layer. Run all four:

```powershell
Remove-Item -Recurse -Force outputs\backend, generated\backend -ErrorAction SilentlyContinue

python main.py --requirements inputs/requirements.txt --phase backend_domain
python main.py --requirements inputs/requirements.txt --phase backend_application
python main.py --requirements inputs/requirements.txt --phase backend_infrastructure
python main.py --requirements inputs/requirements.txt --phase backend_api_layer

python scaffold.py --input outputs/backend/backend_domain.md         --output generated/backend/
python scaffold.py --input outputs/backend/backend_application.md    --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_infrastructure.md --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_api_layer.md      --output generated/backend/ --overwrite
```

This produces all four layers:

```
generated/backend/
├── BookstoreAPI.Domain/          <- Phase backend_domain
├── BookstoreAPI.Application/     <- Phase backend_application
├── BookstoreAPI.Infrastructure/  <- Phase backend_infrastructure
└── BookstoreAPI.API/             <- Phase backend_api_layer
```

---

### Scaffold produces fewer files than expected

**Cause:** `MAX_ITERATIONS` was set too low (e.g. `3`) in `.env`, causing agents to
stop early and write truncated markdown files with incomplete code blocks.

**Fix:** Set it back to the recommended value and re-run the affected phase:

```env
MAX_ITERATIONS=10
```

```powershell
# Re-run just the phase that produced the truncated file
python main.py -r inputs/requirements.txt --phase frontend

# Then scaffold again
python scaffold.py --input outputs/frontend/frontend_architecture.md --output generated/frontend/ --overwrite
```

---

### Scaffold finds no files to extract

**Cause:** The markdown file may not contain code blocks with path comments, or the
agent used an unsupported comment format.

**Fix:** Open the markdown file and check that code blocks start with a path comment
on their first line, e.g.:
```
```jsx
// src/components/MyComponent.jsx
import React from 'react';
```
```

If the agent did not include path comments, re-run that phase with a higher
`MAX_ITERATIONS` to give the agent more reasoning steps to produce complete output.

---

## 🏛️ Architecture Deep Dive

### Design Principles

**Configuration-Driven:** Agent personas and task prompts live in `config/agents.yaml` and `config/tasks.yaml`. Tune any agent's behavior without touching Python.

**Factory Pattern:** `AgentFactory` and `TaskFactory` centralize all CrewAI object construction. Adding a new agent requires one YAML entry and one factory method.

**Error Isolation:** Each phase runs in its own `Crew.kickoff()` call. One failing agent never stops the rest. All errors are captured and included in the final execution report.

**Type Safety:** All configuration and result objects are Pydantic `BaseModel` subclasses, validated at construction time.

**Structured Logging:** Loguru provides colored console output, rotating daily log files, and a separate error-only log file for production monitoring.

### Extending the Pipeline

1. Add agent definition to `config/agents.yaml`
2. Add task definition to `config/tasks.yaml`
3. Add `create_<name>_agent()` to `agents/agent_factory.py`
4. Add `create_<name>_task()` to `crews/task_factory.py`
5. Add `run_phase_N_<name>()` to `crews/sdlc_crew.py`
6. Call it in `run_full_pipeline()`

---

## 🔁 Rerunning the Pipeline (Clean Slate)

If you want to rerun the pipeline — either for a new requirements file or to regenerate
all artifacts from scratch — delete the following directories first. The pipeline and
scaffold tool will recreate them automatically on the next run.

### What to Delete

| Directory | Contents | Safe to Delete? |
|-----------|----------|-----------------|
| `outputs/` | All agent-generated markdown and SQL files | ✅ Yes — recreated by pipeline |
| `reports/` | Code review, bug fix, refactor, execution reports | ✅ Yes — recreated by pipeline |
| `generated/` | Real project files created by `scaffold.py` | ✅ Yes — recreated by scaffold tool |
| `logs/` | Pipeline log files | ✅ Yes — optional, recreated automatically |

### What to Keep

Never delete these — they are your source code and configuration:

```
inputs/requirements.txt   ← your requirements (edit for new project)
.env                      ← your API keys and stack config
main.py                   ← pipeline entry point
scaffold.py               ← scaffold tool
agents/                   ← agent definitions
crews/                    ← pipeline orchestrator
config/                   ← agents.yaml and tasks.yaml
models/                   ← Pydantic data models
tools/                    ← Jira and file tools
utils/                    ← logger, config loader, file utilities
requirements.txt          ← Python package list
venv/                     ← Python virtual environment
```

### Clean Rerun Commands

**Windows (PowerShell):**

```powershell
# Delete all generated output — one command
Remove-Item -Recurse -Force outputs, reports, logs -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force generated -ErrorAction SilentlyContinue

# Then rerun the pipeline
python main.py --requirements inputs/requirements.txt

# Then scaffold the real files again
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

> **Note:** `rmdir /s /q` is Command Prompt (cmd.exe) syntax and will fail in PowerShell.
> Use `Remove-Item -Recurse -Force` in PowerShell instead.
> `-ErrorAction SilentlyContinue` silently skips any directory that doesn't exist yet.

**Windows (Command Prompt / cmd.exe):**

```cmd
rmdir /s /q outputs
rmdir /s /q reports
rmdir /s /q logs
rmdir /s /q generated

python main.py --requirements inputs/requirements.txt
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

**macOS / Linux:**

```bash
# Delete all generated output — one command
rm -rf outputs reports generated logs

# Then rerun the pipeline
python main.py --requirements inputs/requirements.txt

# Then scaffold the real files again
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

### Rerunning a Single Phase Only

If only one phase produced a bad or incomplete result, you do not need to delete
everything. Just delete that phase's output folder and rerun that phase:

```powershell
# Example: rerun only the frontend phase
Remove-Item -Recurse -Force outputs\frontend, generated\frontend -ErrorAction SilentlyContinue
python main.py --requirements inputs/requirements.txt --phase frontend
python scaffold.py --input outputs/frontend/frontend_architecture.md --output generated/frontend/

# Example: rerun all four backend phases (run together — each is one Clean Architecture layer)
Remove-Item -Recurse -Force outputs\backend, generated\backend -ErrorAction SilentlyContinue
python main.py --requirements inputs/requirements.txt --phase backend_domain
python main.py --requirements inputs/requirements.txt --phase backend_application
python main.py --requirements inputs/requirements.txt --phase backend_infrastructure
python main.py --requirements inputs/requirements.txt --phase backend_api_layer
python scaffold.py --input outputs/backend/backend_domain.md         --output generated/backend/
python scaffold.py --input outputs/backend/backend_application.md    --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_infrastructure.md --output generated/backend/ --overwrite
python scaffold.py --input outputs/backend/backend_api_layer.md      --output generated/backend/ --overwrite
```

### Switching Technology Stack

To regenerate all artifacts for a different stack (e.g. switch from React to Angular,
or Python to Java), update `.env` then do a full clean rerun:

```env
FRONTEND_TYPE=angular
BACKEND_TYPE=java
DATABASE_TYPE=sqlserver
```

```powershell
Remove-Item -Recurse -Force outputs, reports, logs, generated -ErrorAction SilentlyContinue
python main.py --requirements inputs/requirements.txt
python scaffold.py --all --outputs-dir outputs/ --output generated/
```

---

## 📝 License

MIT License — free to use, modify, and distribute with attribution.

---

## 🙏 Acknowledgments

Built with:

- [**CrewAI**](https://crewai.com) — Multi-agent orchestration framework
- [**Anthropic Claude**](https://anthropic.com) — claude-sonnet-4 AI language model
- [**Pydantic**](https://pydantic.dev) — Data validation and settings management
- [**Rich**](https://rich.readthedocs.io) — Beautiful terminal formatting
- [**Loguru**](https://loguru.readthedocs.io) — Modern Python logging
- [**PyYAML**](https://pyyaml.org) — YAML configuration parsing
- [**python-dotenv**](https://saurabh-kumar.com/python-dotenv/) — Environment variable management
- **scaffold.py** — Zero-dependency code extraction tool (pure Python standard library)

---

*SDLC CrewAI Enterprise Pipeline — Powered by Anthropic Claude*
