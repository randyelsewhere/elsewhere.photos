# elsewhere.photos

The source of elsewhere.photos: fine-art photography prints by Elsewhere Studio. For now, a coming-soon page.
How changes flow (branch, preview, approval, merge) is in `CLAUDE.md`.

- `public/`: the site, served as-is (page, stylesheet, `_headers`, `robots.txt`).
- `scripts/check_site.py`: the automated check that runs on every pull request.
- `wrangler.jsonc`: Cloudflare Workers config.

## Cloudflare (Workers Builds)

- Production branch: `main`
- Build command: none (leave empty)
- Deploy command: `npx wrangler deploy` (the default)
- Builds for non-production branches: on (gives every PR a preview link)
