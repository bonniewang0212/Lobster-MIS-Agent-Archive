# 🦞 Lobster MIS Agent

### AI-Powered MIS Research & Automated Reporting System

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![Gmail](https://img.shields.io/badge/Gmail-EA4335?style=flat-square&logo=gmail&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=flat-square&logo=json&logoColor=white)
![Cron](https://img.shields.io/badge/Linux-Cron-555555?style=flat-square)
![OpenClaw](https://img.shields.io/badge/OpenClaw-Agent-red?style=flat-square)

---

Python OpenAI API Telegram Bot API Linux Cron SMTP JSON OpenClaw

## 1. Project Overview｜專案簡介

Lobster MIS Agent is an AI-powered research and automated reporting system designed to support continuous learning in Management Information Systems (MIS).

The system integrates large language models, automated task scheduling, persistent case memory, email delivery, and Telegram-based remote control to generate structured business case reports.

本專案旨在透過 AI Agent 自動生成管理資訊系統相關企業案例分析，協助使用者理解企業如何運用資訊科技解決管理問題、推動數位轉型及創造商業價值。

## 2. Project Motivation｜開發動機

As a student interested in Management Information Systems, I wanted to develop an automated learning system that connects theoretical MIS concepts with practical business applications.

Instead of manually collecting and organizing business cases every day, I developed an AI-powered workflow that generates structured case analyses and delivers reports through Gmail and Telegram.

The project also explores how AI agents can be integrated with external services, automated workflows, persistent memory, and security mechanisms.

## 3. Key Features｜核心功能

- **AI-Powered Case Analysis:** Generates structured MIS case studies using OpenAI GPT-4.1-mini, targeting two cases per execution.
- **Automated Scheduling:** Executes daily tasks at 08:15 through Linux Cron.
- **Telegram Remote Control:** Supports seven commands for remote task management.
- **Persistent Memory:** Stores historical case titles in JSON to reduce repetitive case generation.
- **Automated Email Delivery:** Sends Markdown reports through Gmail SMTP over SSL.
- **Modular Prompt Engineering:** Separates agent identity, behavior, workflow, and tool specifications into Markdown configuration files.
- **Security Guardrails:** Implements recipient restrictions, Telegram chat authorization, environment-based credential management, and daily email limits.
- **Logging and Monitoring:** Records execution status, email delivery results, and errors.
  
## 4. System Architecture｜系統架構

```mermaid
flowchart TD
    A[Linux Cron - Daily 08:15] --> C[main.py]
    B[Telegram Bot - /report] --> C
    C --> D[Security and Status Checks]
    D --> E[Prompt Engineering]
    F[Markdown Configuration] --> E
    G[JSON Case Memory] --> E
    E --> H[OpenAI API]
    H --> I[MIS Report Generation]
    I --> J[Update Case Memory]
    J --> K[Markdown Report Storage]
    K --> L[Gmail SMTP Delivery]
    K --> M[Telegram Report Retrieval]
    C --> N[Execution Logs]
    B --> O[Status Management]
    O --> D
```

## 5. Technology Stack｜技術架構

| Technology | Application |
|---|---|
| Python | Core application development |
| OpenAI API | AI-powered business case generation |
| GPT-4.1-mini | Large language model |
| Telegram Bot API | Remote control interface |
| Gmail SMTP SSL | Automated email delivery |
| Linux Cron | Scheduled task execution |
| JSON | Persistent case memory |
| Markdown | Prompt configuration and report generation |
| python-dotenv | Environment variable management |
| Subprocess | Cross-process execution |
| Ubuntu Linux | Deployment environment |
| OpenClaw | Initial agent development environment |

## 6. Telegram Commands｜遠端控制指令

| Command | Description |
|---|---|
| `/start` | Display available commands |
| `/status` | Check current agent status |
| `/report` | Trigger report generation and email delivery |
| `/today` | Retrieve today's report |
| `/pause` | Pause future task execution |
| `/resume` | Resume task execution |
| `/logs` | Display the latest execution logs |

## 7. Report Structure｜報告架構

Each daily report is designed to contain two MIS case studies following a structured analytical framework.

| Analysis Component | Description |
|---|---|
| 1. Case Title | Identify the company and MIS application |
| 2. Business Background | Understand the business context |
| 3. MIS Problem | Identify organizational and information system challenges |
| 4. Technology or Information System Used | Examine the technologies adopted |
| 5. Solution Implementation | Explain the implementation process |
| 6. Business Impact and Results | Evaluate business value and outcomes |
| 7. Risks and Limitations | Identify potential risks and challenges |
| 8. Management Insights | Extract strategic and managerial implications |
| 9. Discussion Questions | Encourage critical thinking |

### Daily Report Summary

Each report also includes:

- **Executive Summary**
- **Key Takeaways**
- **Daily MIS Learning Focus**

## 8. Project Structure｜專案結構

```text
Lobster-MIS-Agent/
├── main.py
├── telegram_bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── AGENTS.md
├── IDENTITY.md
├── SOUL.md
├── TOOLS.md
├── HEARTBEAT.md
├── BOOTSTRAP.md
├── deployment/
│   └── crontab.example
├── reports/
│   └── sample_report.md
└── README.md
```

## 9. Installation｜安裝方式

### Step 1 — Clone the repository

```bash
git clone https://github.com/bonniewang0212/Lobster-MIS-Agent.git
cd Lobster-MIS-Agent
```

### Step 2 — Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure environment variables

```bash
cp .env.example .env
nano .env
```

Provide your own OpenAI API key, Gmail credentials,
authorized recipient, Telegram Bot Token, and Telegram Chat ID.

> **Security Note:** Never commit the `.env` file to GitHub.

## 10. Usage｜使用方式

### 10.1 Manual Report Generation

Generate a report manually:

```bash
python main.py
```

### 10.2 Telegram Remote Control

Start the Telegram control center in a separate terminal
with the virtual environment activated:

```bash
python telegram_bot.py
```

### 10.3 Automated Daily Execution

Configure daily execution using Linux Cron:

```bash
crontab -e
```

Add the following schedule:

```cron
15 8 * * * cd /path/to/Lobster-MIS-Agent && .venv/bin/python main.py
```

Replace the example path with the actual project directory.

The agent is scheduled to run every day at 08:15
according to the Linux system time.
## 11. Security Design｜安全設計

The system includes the following application-level security mechanisms:

| Security Mechanism | Purpose |
|---|---|
| Environment Variables | Protect API keys and credentials |
| Email Recipient Whitelist | Restrict unauthorized email delivery |
| Telegram Chat ID Authorization | Prevent unauthorized remote control |
| Daily Email Limit | Reduce excessive email delivery |
| Email Subject Restriction | Maintain a predefined email subject |
| Pause and Resume Control | Manage future agent execution |
| Execution Logging | Monitor task status and errors |
| Permission Separation | Separate AI-generated content from email delivery permissions |

These mechanisms provide basic application-level safeguards
and are not intended to represent a comprehensive
production security solution.

## 12. System Demonstration｜實際執行成果

This section demonstrates the actual execution results of
Lobster MIS Agent, including AI-generated reports,
Telegram remote control, and system monitoring.

### 12.1 Telegram Remote Control

The Telegram Bot allows users to remotely monitor
the agent, trigger report generation, retrieve reports,
and inspect execution logs.

| Remote Control | Execution Logs |
|:---:|:---:|
| <img src="docs/screenshots/telegram-control.png" width="280"> | <img src="docs/screenshots/telegram-logs.png" width="280"> |
| Agent status and report generation | Execution monitoring and email delivery status |

The screenshots demonstrate:

- Agent status monitoring through `/status`
- Manual report generation through `/report`
- Daily report retrieval through `/today`
- Execution log inspection through `/logs`
- Successful email delivery as recorded by the application

### 12.2 AI-Generated MIS Report

**Report Date:** June 7, 2026

The sample report contains two MIS case studies.

| Company | Technology | Business Application |
|---|---|---|
| Amazon | Machine Learning, AI, IoT | Warehouse and logistics management |
| TSMC | ERP, MES, SCM | Manufacturing and supply chain integration |

#### Case Study Analysis

<img src="docs/screenshots/report-01.png" width="100%">

<img src="docs/screenshots/report-02.png" width="100%">

<img src="docs/screenshots/report-03.png" width="100%">

#### Executive Summary and Learning Outcomes

<img src="docs/screenshots/report-04.png" width="100%">

**[View Full Sample MIS Report](reports/sample_report.md)**

> **Note:** The sample contains AI-generated analysis
> that has not been independently fact-checked.


### 12.3 Automated Gmail Delivery

The agent automatically delivers generated MIS reports
through Gmail SMTP over SSL.

The following screenshot demonstrates an actual email
received on June 5, 2026, at 08:15 AM, consistent with
the configured Linux Cron schedule.

<img src="docs/screenshots/gmail-delivery.png" width="800">

**Demonstrated functionality:**

- Automated email delivery
- Scheduled task execution
- Date-based email subject generation
- Report attachment delivery
- Gmail SMTP integration

> **Known Limitation:** The email was classified as spam
> by Gmail. Email deliverability remains an area for
> future improvement.

### 12.4 Demonstrated Capabilities

| Capability | Evidence |
|---|---|
| AI Report Generation | Structured MIS case reports |
| Remote Task Execution | Telegram Bot commands |
| Persistent Memory | Case memory update logs |
| Email Automation | SMTP success logs |
| System Monitoring | Timestamped execution logs |
| Security Checks | Safety and daily email limit logs |

## 13. Current Limitations｜目前限制

- **Live Web Search:** The current implementation relies on LLM-generated case analysis rather than live web search.
- **Fact Verification:** Generated business facts and quantitative claims require independent verification.
- **Case Deduplication:** Duplicate prevention relies on historical case titles and prompt instructions.
- **PDF Export:** PDF report generation is not currently implemented.
- **Concurrency:** Concurrent execution protection requires further improvement.
- **Deployment:** Scheduled execution requires an active Linux environment.
  
## 14. Future Improvements｜未來開發方向

### Data Retrieval & AI Enhancement

- [ ] Real-time news and business information retrieval
- [ ] RSS and external data source integration
- [ ] Source citation and fact verification
- [ ] Retrieval-Augmented Generation (RAG)

### Data & Memory Management

- [ ] Semantic case deduplication
- [ ] Database-based memory management

### System Functionality

- [ ] PDF report generation
- [ ] Web-based monitoring dashboard

### Software Engineering & Deployment

- [ ] Automated testing
- [ ] Docker deployment
- [ ] Email deliverability optimization
- [ ] Email delivery failure detection and retry mechanism

## 15. Author｜作者資訊

**Bonnie Wang**

GitHub: [@bonniewang0212](https://github.com/bonniewang0212)

### Areas of Interest

- Management Information Systems (MIS)
- Artificial Intelligence Applications
- Data Analytics
- Business Intelligence
- Digital Transformation

---

Developed as a personal project to explore AI agents,
system integration, workflow automation, and practical
applications of Management Information Systems.
