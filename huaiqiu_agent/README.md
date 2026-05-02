# 🚀 AI Implementation Assistant Agent

> An AI-powered multi-agent system for troubleshooting and implementation scenarios, powered by RAG, tool-calling, and LLM orchestration.

---

## ✨ Features

- 🔍 Retrieval-Augmented Generation (RAG)
- 🤖 Multi-Agent Architecture (Planner / Executor / Reviewer)
- 🧠 LLM-based Tool Routing (dynamic decision making)
- 📊 Vector Database (Milvus)
- 🧾 Ticket System Simulation
- 📜 Log Analysis Capability
- 💬 Chat UI with Session Memory
- 🐳 Docker Deployment Ready

---

## 🖥️ Demo

![Demo](./screenshots/demo.png)

---

## 🧠 Architecture

See: [docs/architecture.md](./docs/architecture.md)

---

## ⚙️ Quick Start

```bash
git clone https://github.com/yourname/xiaomi-ai-agent.git
cd xiaomi-ai-agent

pip install -r requirements.txt
cp .env.example .env

# start milvus first
docker run -d -p 19530:19530 milvusdb/milvus:v2.3.0

python ingest.py
uvicorn app:app --reload