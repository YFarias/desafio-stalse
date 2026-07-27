# Mini Inbox — Desafio Técnico Stalse

MVP fullstack de tickets: FastAPI + SQLite, Next.js, ETL com pandas (Kaggle) e webhook n8n.

Documento do desafio: [`doc/[STALSE] Teste técnico FullStack Python+Nextjs.pdf`](doc/[STALSE]%20Teste%20técnico%20FullStack%20Python+Nextjs.pdf)

---

## Descrição

Entrega do teste técnico **Stalse — Mini Inbox**, com foco no **MVP bem feito**.

O projeto cobre o pedido do PDF:

1. **Backend** — listar tickets, alterar `status`/`priority`, devolver métricas do pandas  
2. **Frontend** — `/tickets` (tabela + busca + detalhe/edição) e `/dashboard` (métricas)  
3. **Dados** — script pandas a partir de dataset Kaggle → `data/processed/metrics.json`  
4. **n8n** — 1 webhook quando o ticket for `closed` ou `priority=high`  

### Stack (conforme o desafio)

- Python (FastAPI) + SQLite  
- Next.js (App Router)  
- pandas (ETL a partir de dataset Kaggle)  
- n8n (1 workflow com Webhook)  

### Dataset (Kaggle)

CSV em `data/raw/customer_support_tickets.csv` (customer support tickets).

Link do dataset no Kaggle: *(adicione aqui a URL pública da página do dataset)*.

### Status do MVP

| Requisito do PDF | Status |
|------------------|--------|
| `GET /tickets`, `PATCH /tickets/{id}`, `GET /metrics` | Feito |
| Seeds ~20 tickets + SQLite | Feito |
| `/tickets` com colunas pedidas + busca | Feito |
| Detalhe do ticket + mudança de status/priority | Feito |
| `/dashboard` com `GET /metrics` | Feito |
| ETL pandas → `metrics.json` | Feito |
| n8n: webhook + `workflow.json` + print | Pendente |
| 1–2 prints da interface (e do n8n) | Pendente |

---

## Como instalar e rodar

### Pré-requisitos

- Docker Desktop **ou** Python 3.12+ e Node.js 20+

### Opção 1 — Docker

Na raiz do repositório:

```bash
docker compose up --build
```

| Serviço | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |

Parar: `Ctrl+C` ou `docker compose down`.

### Opção 2 — Local

**Backend**

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate          # Windows
# source venv/bin/activate       # Linux/macOS
pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

**ETL** (regenerar métricas, com o CSV em `data/raw/`):

```bash
python data/etl.py
```

**Frontend**

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

---

## Como usar

### Frontend

1. http://localhost:3000 → **Dashboard** (`GET /metrics`)  
2. **Tickets** → tabela (`created_at`, cliente, canal, assunto, status, priority) + busca  
3. Clique na linha → detalhe  
4. Editar → altera `status` ou `priority` (`PATCH /tickets/{id}`)  

### API

Documentação interativa: http://localhost:8000/docs

- `GET /tickets/`  
- `PATCH /tickets/{id}` — ex.: `{ "status": "closed" }` ou `{ "priority": "high" }`  
- `GET /metrics/`  

### n8n (MVP do PDF)

Quando um ticket virar `status=closed` **ou** `priority=high`, o backend envia `POST` ao webhook do n8n.

Exemplo de payload:

```json
{
  "event": "ticket.updated",
  "ticket_id": "uuid-do-ticket",
  "status": "closed",
  "priority": "high",
  "subject": "Compatibilidade de periféricos"
}
```

Entregar em `/n8n`:

- `workflow.json`  
- `screenshot.png`  

### Estrutura (sugerida no PDF)

```text
/backend
/frontend
/data
  ├─ raw/
  ├─ processed/
  └─ etl.py
/n8n
  ├─ workflow.json
  └─ screenshot.png
README.md
```

### Screenshots

Inclua 1–2 prints da interface (e do n8n) no README ou em `/screenshots`:

```md
![Dashboard](screenshots/dashboard.png)
![Tickets](screenshots/tickets.png)
![n8n](n8n/screenshot.png)
```

---

## Entrega

Conforme o PDF:

1. Repositório público no GitHub  
2. E-mail com o link para **rafael@stalse.com**  
   - Assunto: `[Entrega Teste Técnico Stalse] Seu Nome Completo`  
3. Projeto rodando localmente (deploy não é obrigatório)  
4. Prazo sugerido: **5 dias corridos** após o envio do desafio  
