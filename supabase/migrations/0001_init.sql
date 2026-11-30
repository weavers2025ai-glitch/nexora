-- Creative Hub — initial schema (Phase 1 foundation)
-- Apply with: supabase db push   (after linking a Supabase project)
-- Passwords/OTPs are handled by Supabase Auth and are never stored here.

create extension if not exists pgcrypto;

create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  username text unique not null,
  display_name text,
  user_type text not null default 'General User',
  country text,
  avatar_url text,
  created_at timestamptz not null default now()
);

create table if not exists public.roles (
  id text primary key,
  label text not null
);
insert into public.roles (id,label) values
 ('super_admin','Super Admin'),('administrator','Administrator'),
 ('content_manager','Content Manager'),('moderator','Moderator'),
 ('finance_manager','Finance Manager'),('resource_manager','Resource Manager'),
 ('support_agent','Support Agent'),('member','Member')
on conflict (id) do nothing;

create table if not exists public.user_roles (
  user_id uuid references public.profiles(id) on delete cascade,
  role_id text references public.roles(id),
  primary key (user_id, role_id)
);

create table if not exists public.assets (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  kind text not null check (kind in ('png','vector','template','font','image','document')),
  category text,
  tags text[] default '{}',
  file_path text,
  preview_path text,
  licence text,
  source text,
  is_premium boolean not null default false,
  downloads int not null default 0,
  created_by uuid references public.profiles(id),
  created_at timestamptz not null default now()
);

create table if not exists public.ai_generations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.profiles(id) on delete cascade,
  tool text not null,
  provider text,
  prompt text,
  result_path text,
  credits_used int not null default 0,
  status text not null default 'pending',
  created_at timestamptz not null default now()
);

create table if not exists public.ai_credits (
  user_id uuid primary key references public.profiles(id) on delete cascade,
  balance int not null default 0
);

create table if not exists public.cv_projects (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.profiles(id) on delete cascade,
  title text not null,
  data jsonb not null default '{}',
  template text,
  updated_at timestamptz not null default now()
);

create table if not exists public.website_projects (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.profiles(id) on delete cascade,
  name text not null,
  data jsonb not null default '{}',
  updated_at timestamptz not null default now()
);

create table if not exists public.marketplace_listings (
  id uuid primary key default gen_random_uuid(),
  seller_id uuid references public.profiles(id) on delete cascade,
  title text not null,
  category text,
  price_cents int,
  status text not null default 'pending_review',
  created_at timestamptz not null default now()
);

create table if not exists public.conversations (
  id uuid primary key default gen_random_uuid(),
  is_group boolean not null default false,
  name text,
  created_at timestamptz not null default now()
);

create table if not exists public.conversation_members (
  conversation_id uuid references public.conversations(id) on delete cascade,
  user_id uuid references public.profiles(id) on delete cascade,
  primary key (conversation_id, user_id)
);

create table if not exists public.messages (
  id uuid primary key default gen_random_uuid(),
  conversation_id uuid references public.conversations(id) on delete cascade,
  sender_id uuid references public.profiles(id),
  body text,
  attachment_path text,
  created_at timestamptz not null default now()
);

create table if not exists public.moderation_reports (
  id uuid primary key default gen_random_uuid(),
  reporter_id uuid references public.profiles(id),
  target_type text not null,
  target_id uuid,
  reason text,
  status text not null default 'open',
  created_at timestamptz not null default now()
);

create table if not exists public.earning_opportunities (
  id uuid primary key default gen_random_uuid(),
  platform_name text not null,
  official_url text not null,
  category text,
  country_eligibility text,
  payment_methods text,
  min_withdrawal text,
  conditions text,
  last_verified_at date,
  is_active boolean not null default false
);

create table if not exists public.referrals (
  id uuid primary key default gen_random_uuid(),
  referrer_id uuid references public.profiles(id) on delete cascade,
  referred_id uuid references public.profiles(id) on delete cascade,
  created_at timestamptz not null default now(),
  unique (referred_id)
);

create table if not exists public.wallet_transactions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.profiles(id) on delete cascade,
  kind text not null,
  points int not null,
  status text not null default 'pending',
  reference text,
  description text,
  created_at timestamptz not null default now()
);

create table if not exists public.enquiries (
  id uuid primary key default gen_random_uuid(),
  name text, email text, phone text, service text, message text,
  created_at timestamptz not null default now()
);

create table if not exists public.audit_logs (
  id uuid primary key default gen_random_uuid(),
  actor_id uuid references public.profiles(id),
  action text not null,
  target text,
  created_at timestamptz not null default now()
);

-- Row Level Security: public reads for catalogue data, owner-only writes.
alter table public.assets enable row level security;
alter table public.enquiries enable row level security;
alter table public.profiles enable row level security;
alter table public.cv_projects enable row level security;
alter table public.website_projects enable row level security;
alter table public.wallet_transactions enable row level security;

create policy "assets public read" on public.assets for select using (true);
create policy "enquiries insert" on public.enquiries for insert with check (true);
create policy "profiles public read" on public.profiles for select using (true);
create policy "profiles owner write" on public.profiles for update using (auth.uid() = id);
create policy "cv owner all" on public.cv_projects for all using (auth.uid() = user_id);
create policy "websites owner all" on public.website_projects for all using (auth.uid() = user_id);
create policy "wallet owner read" on public.wallet_transactions for select using (auth.uid() = user_id);

-- Storage buckets (create in Supabase dashboard or via storage API):
--   public-assets (public read), private-uploads (owner-only, signed URLs)
