# Creative Hub — Environment Capability Report (2026-11-30)

Inspected before development, as requested. Nothing below is assumed; each line
was checked in this environment.

| # | Capability | Status | Evidence |
|---|---|---|---|
| 1 | Create/manage project repository | ✅ Available | GitHub connector connected; public repo `weavers2025ai-glitch/nexora` created |
| 2 | Create/edit frontend & backend files | ✅ Available | VM filesystem + editor tools |
| 3 | Terminal, install packages, builds | ✅ Available | Node v24.22.1, npm 10.9.4, npm registry ping OK, Python 3.12, git 2.43 |
| 4 | Connect to GitHub | ✅ Connected | `/opt/hatch/bin/github status` → connected; `push_files` available |
| 5 | External PostgreSQL | ⚠️ Not connected | No database connector is linked. Needs a Supabase project + credentials via secure entry |
| 6 | Supabase / backend service | ⚠️ Not connected | No Supabase connector exists in the catalogue. Integration path: `@supabase/supabase-js` + SQL migrations in `supabase/migrations/` once a project is connected |
| 7 | Auth, email OTP, SMS OTP | ⚠️ Needs provider | Supabase Auth covers email + password reset; SMS OTP needs an SMS provider (e.g. Twilio) configured inside Supabase |
| 8 | File storage & image processing | ◐ Partial | Browser canvas processing works now (compress/convert/resize/heatmap). Production storage: Supabase Storage buckets + policies (in migration). Malware scanning needs a provider |
| 9 | Production deployment | ◐ Partial | GitHub Pages preview: available now. Vercel connector exists but is **not connected** — user sign-in required |
| 10 | Downloadable source ZIP | ✅ Available | ZIP created locally and test-extracted; excludes secrets, `node_modules`, build output |

## Missing integrations (need user approval / accounts)
1. **Supabase project** — database, auth, storage, realtime. User creates a free
   project, then keys are entered through the secure vault flow (never in chat).
2. **Vercel account connection** — production hosting for the Next.js app.
3. **AI providers** — image generation, background removal, upscaling, text AI.
   Each needs its own API key; tools show "API not connected" until then.
4. **SMS provider** — for phone OTP (configured inside Supabase Auth).
5. **Payment provider** — Stripe connector exists; activation only after country
   and compliance confirmation for marketplace payouts.
6. **Email sending** — transactional email provider for verification/notifications.

## Recommended stack
- **Production app:** Next.js (React + TypeScript) with Tailwind CSS, component
  architecture, server routes for privileged logic.
- **Database/Auth/Storage/Realtime:** Supabase (PostgreSQL + RLS policies).
- **Hosting:** Vercel (app) + GitHub (source ownership).
- **AI:** provider abstraction layer (`lib/ai/providers`) so providers can be
  swapped without rebuilding tools; credit metering in the database.
- **Phase 1 preview (this build):** static front-end generated from the same
  design system so UI/UX can be approved immediately on GitHub Pages. Local
  browser storage in the preview is **demo-only** and is labelled as such;
  it is not presented as a production database.

## ZIP export strategy
`creative-hub-source.zip` contains source, docs, migrations and `.env.example`
(placeholders only). It excludes real keys, user uploads, database contents and
build artefacts. The ZIP is test-extracted before delivery.

## Phases
1. Foundation — repo, design system, preview UI, schema, admin foundation *(now)*
2. Agency website — content editor wired to database
3. Creative resources — uploads/downloads with licence records
4. AI Studio — provider integrations + credits
5. CV & website builders — document parsing, saved projects, ZIP export
6. Marketplace & community — sellers, orders, realtime chat, moderation
7. Earn & rewards — verified directory, referral ledger
8. Production — security/perf testing, deployment, final ZIP
