
# AI Telegram Assistant (RAG-style simplified)

**Stack:** FastAPI, simple TF-IDF retriever, optional OpenAI integration, Docker

This sample project demonstrates a production-ready structure for a Telegram AI assistant:
- simple retrieval pipeline (TF-IDF) over a small knowledge base (CSV)
- FastAPI webhook endpoint to receive messages (or run a polling bot)
- modular design to replace the retriever with embeddings + OpenAI in production

## Quickstart
1. Fill `.env` with `TELEGRAM_BOT_TOKEN` (if you want Telegram integration)
2. `docker build -t ai-assistant .` and run a container or run locally:
   ```bash
   pip install -r requirements.txt
   uvicorn app.main:app --reload --port 8200
   ```
3. Use the `/ask` endpoint to get responses:
   ```bash
   curl -X POST http://localhost:8200/ask -H 'Content-Type: application/json' -d '{"text":"How to use the device?"}'
   ```
