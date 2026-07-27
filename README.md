# Mini Inbox — Desafio Técnico Stalse

FastAPI + SQLite · Next.js · pandas (Kaggle) · n8n

PDF: [`doc/[STALSE] Teste técnico FullStack Python+Nextjs.pdf`](doc/[STALSE]%20Teste%20técnico%20FullStack%20Python+Nextjs.pdf)

## Dataset (Kaggle)

https://www.kaggle.com/datasets/waseemalastal/customer-support-ticket-dataset

CSV: `data/raw/customer_support_tickets.csv` → métricas em `data/processed/metrics.json`

## Como rodar

**Docker**

```bash
docker compose up --build
```

| Serviço | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| API / Swagger | http://localhost:8000 · http://localhost:8000/docs |

**Local**

```bash
# backend
cd backend
python -m venv venv
.\venv\Scripts\activate          # Windows
# source venv/bin/activate       # Linux/macOS
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000

# ETL (opcional)
python data/etl.py

# frontend
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

## API

- `GET /tickets/`
- `PATCH /tickets/{id}` — `{ "status": "closed" }` ou `{ "priority": "high" }`
- `GET /metrics/`

## Webhook n8n

POST do backend quando o ticket vira `status=closed` ou `priority=high`.

```env
N8N_WEBHOOK_URL=http://localhost:5678/webhook/trigger-ticker-status
```

(No Docker: `http://host.docker.internal:5678/webhook/trigger-ticker-status`)

**Payload**

```json
{
  "event": "ticket_closed",
  "ticket_id": "d7a36928-a87a-5ea4-839b-fc4d4c5bb5b5",
  "customer_name": "Fernanda Costa",
  "status": "closed",
  "priority": "high",
  "triggered_at": "2026-07-27T17:52:03.047433Z"
}
```

`event`: `ticket_closed` | `ticket_high_priority`

Export: `n8n/workflow.json` · Print: `n8n/fluxo.pdf`

## Estrutura

```text
/backend  /frontend  /data  /n8n  /screenshots  README.md
```

## Screenshots

![Dashboard](screenshots/dashboard-page.jpg)
![Tickets](screenshots/tickets-page.jpg)
![n8n](screenshots/print-1-webhook.jpg)

