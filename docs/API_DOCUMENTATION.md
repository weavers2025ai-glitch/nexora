# API Documentation

Production API (Next.js server routes, Phase 2+):

- `GET /api/health` — integration status per provider (database, storage, AI, SMS, payments)
- `POST /api/enquiries` — validated contact/quote submission → `enquiries` table
- `GET /api/assets?kind=&category=&q=` — catalogue search with licence metadata
- `POST /api/ai/:tool` — provider-abstracted AI jobs; returns `503` with
  `{"configured": false}` when the provider key is missing (never fake results)
- `POST /api/websites/:id/export` — generates a real ZIP of the saved project
- Admin routes require a role check server-side and write `audit_logs` entries.

All secrets come from environment variables (see `.env.example`).
