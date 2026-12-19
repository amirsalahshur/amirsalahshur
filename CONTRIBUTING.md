# Contributing to Amir Salahshur's portfolio

## Development

Use Node.js 20 (the GitHub Pages build version) and npm.

```bash
npm ci
npm run dev
npm run lint
npm run build
```

The build produces a static site in `out/`. GitHub Actions deploys the default branch to GitHub Pages. The default production base path is `/amirsalahshur`. Set `NEXT_PUBLIC_SITE_URL` to an owned, verified custom domain and configure GitHub Pages accordingly if a custom domain is needed. The previous custom domain is no longer linked.

## Structure

- `data/portfolio.ts` — public professional information, projects, and technical capabilities.
- `app/page.tsx` — portfolio sections and the print-friendly résumé.
- `components/PortfolioControls.tsx` — project filters, theme switching and print control.
- `app/globals.css` — design tokens, responsive layout, accessibility and print styles.
- `app/layout.tsx` — site metadata, canonical configuration and theme provider.
- `public/` — static assets, social preview and GitHub Pages configuration.
- `README.md` — public GitHub profile.

## Content and quality

Keep project descriptions factual, concise and consistent with the GitHub profile. Distinguish prototypes, sandbox implementations, ongoing work and confirmed production releases. Do not publish private repository links, sensitive client details, unverified metrics, testimonials or credentials.

Before submitting a change, run the linter and production build. Check keyboard navigation, links, both color themes, mobile and desktop layout, project filters and the print résumé. Include reproduction steps and screenshots when reporting interface issues.
