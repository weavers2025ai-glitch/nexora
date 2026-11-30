# Deployment

- Preview: GitHub Pages from the `nexora` repo (main branch, root folder).
- Production: connect Vercel, import the repo, set environment variables from
  `.env.example`, deploy. Supabase provides database/auth/storage; run
  `supabase db push` before first deploy.
- Never commit real keys. Rotate any key that was ever shared in plain text.
