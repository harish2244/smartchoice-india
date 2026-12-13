# SmartChoice India
**Better Spaces. Smarter Purchases.**

An India-focused buying-advice publication covering workspace furniture, ergonomics, computing and practical home improvement.

## Stack
Static HTML/CSS/JS for a fast, low-cost site. GitHub is the source of truth. GitHub Actions will run quality checks, scheduled monitoring and AI-assisted editorial workflows when credentials are configured.

## Editorial rules
- Never invent product prices, specifications, ratings, reviews or test results.
- Distinguish desk research from hands-on testing.
- Keep AI-generated articles in draft/review until source checks pass.
- Display affiliate disclosures next to affiliate recommendations.
- Keep API keys and hosting credentials only in GitHub Actions Secrets.
- Do not publish thin or mass-produced pages.

## Required setup before production
1. Add a verified custom domain and configure DNS.
2. Add OpenAI API key as `OPENAI_API_KEY` only after separate API billing is approved.
3. Add Search Console and analytics after privacy configuration.
4. Add Namecheap FTP/SFTP credentials as Actions Secrets only after hosting is purchased.
5. Test backup and restore before enabling automatic deployment.

## Repository structure
- `index.html`: homepage
- `assets/site.css`: styles
- `guides/`: editorial guides
- `editorial/`: policy and content workflow
- `.github/workflows/`: checks, monitoring and future AI pipeline

This is an initial technical foundation, not yet a fully monetised or deployed business.
