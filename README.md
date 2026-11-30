# Creative Hub Creative Hub

AI-powered graphic designer digital hub — Phase 1 front-end.

## What works now (browser-side)
- Premium responsive UI with light/dark mode and PWA shell
- Resource library with real SVG/PNG downloads, search and filters
- Font library with live preview (Google Fonts, licences listed)
- Creative tools: image compressor/converter, template logo maker (SVG export),
  content generator, attention heatmap (prediction), palette, QR, DPI, CMYK
- CV builder with print/PDF and HTML download
- Website builder with live preview and genuine ZIP export
- Local demo auth, marketplace jobs/proposals, earn tasks, referral points wallet
- Admin panel at `admin/admin.html` (password `admin1234`): settings, content
  editing, enquiries, users, integration status, backup export/import

## Integration pending (needs server + API keys)
Cloud AI image generation, background removal, upscaling, real-time chat/calls,
phone OTP, payments/escrow and the production database. These are clearly marked
in the UI and configured from the admin panel — nothing is faked.

## Run
Open `index.html` in a browser, or serve the folder with any static host.
Regenerate pages after editing `build.py` with `python3 build.py`.
