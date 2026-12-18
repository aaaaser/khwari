# KHWARI AI Ecosystem

### Multi-Agent Intelligence System

An extensible, modular, and department-based AI agent ecosystem powered by Google Gemini.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-8E75B2?logo=googlegemini&logoColor=white" alt="Google Gemini">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey" alt="Platform">
  <img src="https://img.shields.io/badge/Development-In%20Progress-orange" alt="Development Status">
  <img src="https://img.shields.io/badge/Architecture-Multi--Agent-success" alt="Architecture">
</p>

---

## Overview

**KHWARI** is a modular Multi-Agent AI ecosystem designed to coordinate multiple AI agents across different departments.

Each department has its own agents, responsibilities, configurations, knowledge base, memory, and permissions. The system is designed around a centralized core that manages agent execution, API connections, storage, and task coordination.

KHWARI currently follows a **CLI-first development approach**, with a web dashboard planned for future development.

### Core Concepts

- **Multi-Department:** Independent departments with specialized responsibilities.
- **Multi-Agent:** Multiple agents working under a department.
- **Centralized Core:** Shared infrastructure for managing agents and system operations.
- **Agent Identity:** Every agent has its own name, role, configuration, and system prompt.
- **Department Isolation:** Separate configuration, memory, and access permissions.
- **Scalable Architecture:** Designed for future expansion.

---

## Departments

| Department | Description | Status |
|---|---|---|
| JINGGATECH | Technology, research, and digital operations | In Development |
| PERSONAL | Personal productivity and assistance | Planned |
| CREAJI | Creative production, content, and design | Planned |

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | AI model provider |
| Google GenAI SDK | Gemini integration |
| PyYAML | YAML configuration management |
| Python Dotenv | Environment variable management |
| JSON | Metadata and lightweight data storage |
| Git | Version control |
| PowerShell | Windows development environment |

---

## Project Structure

```text
khwari/
├── apps/
│   ├── cli/
│   │   ├── main.py
│   │   └── commands/
│   └── dashboard/
│
├── core/
│   ├── orchestrator/
│   ├── agent_engine/
│   ├── api_manager/
│   ├── memory_manager/
│   ├── tool_manager/
│   ├── task_manager/
│   ├── permission_manager/
│   └── storage_manager/
│
├── divisions/
│   ├── jinggatech/
│   │   └── agents/
│   ├── personal/
│   └── creaji/
│
├── config/
├── infrastructure/
├── monitoring/
├── storage/
│   ├── workspace/
│   ├── shared/
│   ├── metadata/
│   └── temp/
│
├── scripts/
├── tests/
├── docs/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

> Some directories represent planned modules and may not have an implementation yet.

---

## Requirements

Before installing KHWARI, make sure the following software is available:

- Python 3.10 or newer
- Git
- Google AI Studio API Key
- Internet connection
- Visual Studio Code (recommended)

---

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd khwari
```

### 2. Create Virtual Environment

**Windows:**

```powershell
python -m venv .venv
```

**Linux:**

```bash
python3 -m venv .venv
```

### 3. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Environment Configuration

KHWARI uses environment variables to manage API credentials.

### 1. Create Environment File

Copy `.env.example` to `.env`.

**Windows:**

```powershell
Copy-Item .env.example .env
```

**Linux:**

```bash
cp .env.example .env
```

### 2. Configure API Keys

```env
APP_NAME=KHWARI
APP_ENV=development

GEMINI_API_KEY_JINGGATECH=your_api_key_here
GEMINI_API_KEY_PERSONAL=
GEMINI_API_KEY_CREAJI=
```

Get your Gemini API Key:

[Google AI Studio](https://aistudio.google.com/apikey)

> Never commit your `.env` file or expose your API credentials publicly.

---

## Running KHWARI

Make sure the virtual environment is activated.

Start the CLI application:

```bash
python apps/cli/main.py
```

### Main Menu

```text
===============================================
              KHWARI AI ECOSYSTEM
          MULTI-AGENT INTELLIGENCE SYSTEM
===============================================

MAIN MENU

[1] JINGGATECH
[2] PERSONAL
[3] CREAJI
[4] AGENT MANAGEMENT
[5] API MANAGEMENT
[6] STORAGE MANAGER
[7] SYSTEM MONITOR
[0] EXIT

KHWARI >
```

The available menus depend on the current implementation.

---

## Agent Architecture

Each AI agent is designed to have an independent identity and configuration.

Example: JINGGATECH Research Agent.

```text
divisions/
└── jinggatech/
    └── agents/
        └── research/
            ├── agent.py
            ├── config.yaml
            ├── system_prompt.md
            ├── tools.py
            ├── knowledge/
            ├── memory/
            └── reports/
```

### Current Agent

| Agent | ID | Role | Department |
|---|---|---|---|
| RIZAL | jinggatech_rizal | Research Specialist | JINGGATECH |

### Agent Responsibilities

- Market research
- Competitor analysis
- Trend analysis
- Product research
- Business opportunity analysis
- Research reporting

---

## Storage Architecture

KHWARI uses a centralized storage concept to organize agent-generated files.

```text
storage/
├── workspace/
│   ├── jinggatech/
│   ├── personal/
│   └── creaji/
│
├── shared/
│   ├── jinggatech/
│   ├── personal/
│   └── creaji/
│
├── metadata/
│   └── file_registry.json
│
└── temp/
```

| Directory | Purpose |
|---|---|
| workspace | Individual agent workspace |
| shared | Shared department files |
| metadata | File registry and metadata |
| temp | Temporary files |

---

## Monitoring

Planned monitoring capabilities include:

- API usage tracking
- Token consumption tracking
- Agent activity logs
- Department activity
- Task execution history
- API quota monitoring

**Note:** Token consumption and remaining API quota are different metrics. Actual quota availability depends on the Google AI Studio project and model limits.

---

## Development Roadmap

- [x] Initialize Git repository
- [x] Establish project directory structure
- [x] Create initial CLI launcher
- [x] Define department architecture
- [x] Define initial Research Agent
- [ ] Complete RIZAL Research Agent
- [ ] Gemini API Manager
- [ ] Agent Registry
- [ ] Main Orchestrator
- [ ] Storage Manager
- [ ] Memory Manager
- [ ] Tool Manager
- [ ] Permission Manager
- [ ] Task Manager
- [ ] API Quota Monitoring
- [ ] Department Dashboards
- [ ] Main Web Dashboard
- [ ] Linux / VPS Deployment

---

## Development Workflow

Pull the latest changes:

```bash
git pull origin main
```

Create a commit:

```bash
git add .
git commit -m "feat: describe your changes"
```

Push changes:

```bash
git push origin main
```

---

## Troubleshooting

**PyYAML is missing:**

```bash
pip install PyYAML
```

**Google GenAI SDK is missing:**

```bash
pip install google-genai
```

**Python Dotenv is missing:**

```bash
pip install python-dotenv
```

**Virtual environment activation failed:**

Check whether `.venv` exists, then activate it using the appropriate command for your operating system.

---

## Project Principles

- Modular Architecture
- Multi-Agent Collaboration
- Department Isolation
- Centralized Management
- Secure API Management
- Controlled Storage Access
- Scalable Infrastructure

---

## License

License has not been specified yet.

---

<p align="center">
  <strong>KHWARI AI Ecosystem</strong><br>
  One Ecosystem. Multiple Agents. Coordinated Intelligence.
</p>