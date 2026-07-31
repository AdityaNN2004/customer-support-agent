# 🚀 AI-Powered Customer Support Agent

![Python Version](https://img.shields.io/badge/python-3.12%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![LangGraph](https://img.shields.io/badge/LangGraph-0.4.0-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-brightgreen)
![Groq](https://img.shields.io/badge/Groq-LLM-purple)

A production-ready, multi-agent customer support system built with **LangGraph**, **Groq (Llama 3.3)**, and **MySQL**. It automatically routes user queries to specialized agents, checks order status, processes refunds, answers FAQs, and maintains conversation memory—all served through a clean, responsive web interface.

---

## ✨ Features

- 🧠 **Intelligent Routing** – A triage agent classifies intent (`order`, `refund`, `faq`) using structured LLM output.
- 📦 **Order Status** – Extracts order IDs and fetches real-time shipping/delivery info from MySQL.
- 💸 **Refund Processing** – Enforces a 30-day return policy, checks for duplicate refunds, and updates the database.
- 📚 **FAQ Retrieval** – Uses MySQL Full-Text Search to answer policy questions instantly.
- 🔐 **Security** – Input sanitization (PII masking, SQL injection prevention).
- 🗃️ **Conversation Memory** – LangGraph `MemorySaver` keeps context across multiple turns using a `thread_id`.
- 🌐 **Web Interface** – A clean, mobile-friendly chat UI built with vanilla HTML/CSS/JS and served by FastAPI.

---

## 🏗️ Architecture Overview

```
User Query
   │
   ▼
┌─────────────────┐
│   User_Agent    │ (Sanitizes input, masks PII)
└────────┬────────┘
         ▼
┌─────────────────┐
│  Triage_Agent   │ (LLM classifies: order / refund / faq)
└────────┬────────┘
         │
         ├──────────────────────┬──────────────────────┐
         ▼                      ▼                      ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Order Agent   │    │  Refund Agent   │    │    FAQ Agent    │
└────────┬────────┘    └────────┬────────┘    └────────┬────────┘
         │                      │                      │
         └──────────────────────┼──────────────────────┘
                                ▼
                       ┌─────────────────┐
                       │Final Reply Agent│ (Crafts friendly response)
                       └─────────────────┘
```

### Tools Layer (Decoupled from the graph)
- `order_tools.py` – Fetches order status from MySQL.
- `refund_tools.py` – Enforces return policies and records refunds.
- `faq_tools.py` – Executes Full-Text search queries against corporate knowledge tables.

---

## 📂 Project Structure

```text
ai-support-agent/
│
├── config/                  # Configuration & database initialization
│   ├── __init__.py
│   └── database.py          # MySQL connection pool and schema logic
│
├── tools/                   # Decoupled business logic tools
│   ├── __init__.py
│   ├── order_tools.py       # Order status tracking
│   ├── refund_tools.py      # Return window validation & refund logic
│   └── faq_tools.py         # Full-Text Search execution
│
├── graph/                   # Agent logic and LangGraph definition
│   ├── __init__.py
│   ├── state.py             # LangGraph state definitions
│   ├── agents.py            # User, Triage, Specialist, and Final Reply nodes
│   └── workflow.py          # Graph compilation and state tracking
│
├── static/                  # Vanilla frontend assets
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── .env                     # Local environment variables
├── main.py                  # FastAPI server entrypoint
└── requirements.txt         # Production dependencies
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.12+
- MySQL Server instance
- Groq API Key

### 2. Environment Setup
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=support_db
```

### 3. Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/ai-support-agent.git
cd ai-support-agent

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

### 4. Database Setup
The application automatically creates the required schemas and indexes on startup via `config/database.py`. You only need to ensure the database specified in `.env` exists:
```sql
CREATE DATABASE support_db;
```

### 5. Running the Application
```bash
python main.py
```
The application will be live at `http://localhost:8000`.

---

## 🔐 Security & Implementation Details

- **PII Masking**: Credit card patterns matching standard 13-16 digit variations are structurally caught and neutralized before routing.
- **State Integrity**: `AgentState` holds explicit types safeguarding variables across multi-step execution graphs.
- **Race Condition Prevention**: Employs thread-safe connection pooling to handle concurrent client interactions seamlessly.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
