# Installation

Phase 1 preview (static): open `index.html` or serve the folder:
`python3 -m http.server 8000` then visit `http://localhost:8000`.

Production app (Next.js migration): `npm install`, copy `.env.example` to
`.env.local`, fill Supabase values, run migrations, then `npm run dev`.
