# andrewgazelka.github.io

SvelteKit (Svelte 5, TypeScript) prerendered to static files with `adapter-static`. Pushing to `main` builds with Bun and deploys `build/` to GitHub Pages (`.github/workflows/pages.yml`).

- `bun dev`: local server at http://localhost:5173
- `bun run build`: static site in `build/`

## Adding a paper

1. Put the PDF at `static/papers/<slug>.pdf`.
2. Add an entry to `src/lib/papers.ts` (newest first). The home page lists it from there.
3. Write the web version at `src/routes/papers/<slug>/+page.svelte`, copying the structure and classes of `silent-equilibrium` (styles live in `src/app.css`).

SvelteKit 3 notes: config is passed to `sveltekit()` in `vite.config.ts` (there is no `svelte.config.js`), and `$lib` is now `#lib` (mapped in `package.json` `imports`).
