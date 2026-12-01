# Rules for working on elsewhere.photos

This repo is the source of elsewhere.photos, Elsewhere Studio, LLC's fine-art print brand. Randy approves
every change; Claude does the work. The process matches randystephens.co: "randystephens.co: site
operations guide" (Claude Doc, https://claude.ai/artifact/XxBMj1RDs3gi9o8eW8s1nk).

## Never
- Push to `main`, approve a pull request, or merge. Every change goes through a PR Randy approves.
- Put unapproved writing in the repo. Copy is approved in Claude Docs first, in Elsewhere's own voice
  (Elsewhere – Brand guide); branches here are public.
- Commit secrets, `.DS_Store`, editor folders, RAW or full-size originals, or images no page uses.
- Add a dependency, framework, external script, font service, analytics, tracking or store embed
  without Randy asking for it by name.
- Mention Nearby•ish or Randy's consulting work. No cross-promotion.

## Always
- One change per branch and PR. Branch names: `page/`, `fix/`, `style/`, `chore/` + a few words.
- Run `python3 scripts/check_site.py` before opening a PR. Never open one that fails.
- PR description: what changed, why, which pages to check, and anything uncertain.
- Keep the PR to what was asked. Anything else noticed goes in the description as a suggestion.
- Images: WebP, 2400px on the long edge at most, under 500 KB.
- After Randy merges: check the live page, then confirm the branch was deleted and report back.

## How the site is built
- `public/` is the whole site, served as-is. No build step yet.
- Styles live in `public/site.css`; no inline styles or scripts (the security headers block them).
- Cloudflare Workers deploys `main` (`wrangler.jsonc`); other branches get a preview link.
- When the real site starts, it gets a design system and page templates first (brand decided in
  Elsewhere – Brand guide), so every page shares the same header, footer and spacing.
