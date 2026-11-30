# Database

PostgreSQL via Supabase. Schema lives in `supabase/migrations/0001_init.sql`
(profiles, roles, assets, AI generations/credits, CV & website projects,
marketplace, conversations/messages, moderation, earning opportunities,
referrals, wallet ledger, enquiries, audit logs) with Row Level Security.

Apply: create a Supabase project → `supabase link` → `supabase db push`.
Auth passwords and OTPs are managed by Supabase Auth, never stored in tables.
Backups: enable Supabase point-in-time recovery or scheduled `pg_dump` exports;
restore by replaying migrations then loading the dump into a fresh project.
