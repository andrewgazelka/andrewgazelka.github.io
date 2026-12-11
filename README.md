# andrewgazelka.github.io

SvelteKit (Svelte 5, TypeScript) prerendered to static files with `adapter-static`. Pushing to `main` builds with Bun and deploys `build/` to GitHub Pages (`.github/workflows/pages.yml`).

- `bun dev`: local server at http://localhost:5173
- `bun run build`: static site in `build/`

## Adding a paper

From Typst source: `python3 scripts/typst-paper.py paper.typ /tmp/body.html /tmp/abstract.html` drafts the page body
(headings, premise cards, propositions, theorem, objections, citations, cross-references, math, smart quotes) and
marks figures and tables to build by hand. It only reads the `.typ` file. Paste the draft into the page and review it.

1. Add an entry to `src/lib/papers.ts` (newest first). The home page lists it from there.
2. Put its references in `src/lib/<slug>/refs.ts` (shape: `Ref` in `src/lib/components/ref.ts`).
3. Write `src/routes/papers/<slug>/+page.svelte`, copying `silent-equilibrium`: it sets the refs context, then uses
   `H` (numbered headings), `Axiom`, `Prop`, `Objection`, `Cite k="key"` (hover card; `year` for "Penrose (1969)"),
   `Toc`, `Nav` and `Meta` (title, description, share image). Styles shared by all papers live in
   `src/routes/papers/paper.css`.
4. Run `bun run og` and commit `static/og/<slug>.jpg`. It renders the 1200×630 link-preview image from the
   `/og/<slug>/` route (cover shader plus title, from `papers.ts`) in local Chrome. Rerun after retitling a paper.

Build-time typesetting (`src/lib/paper-preprocess.ts`, only for files under `src/routes/papers/`):
`$tex$` and `$$tex$$` become KaTeX HTML (no math JS shipped), and runs of capitals (ASI, METI) become `<abbr>` set in
small caps. Do not put `=>` inside a tag's attributes in paper pages: the small-caps pass splits on `>`.

Covers are WebGL2 fragment shaders on `src/lib/components/ShaderCanvas.svelte`, which supplies size, time and an
eased pointer, and pauses offscreen. `LensSky` (a gravitational lens over a procedural sky) covers The Silent Equilibrium;
`ExperienceField` (a red domain-warped field with contour lines, vivid where the pointer rests) covers Experience as
Ground. A new paper can reuse one or add its own; `src/routes/og/[slug]/+page.svelte` picks the cover for share images.
Without WebGL the CSS gradient and scrim remain.

Per-paper colour: wrap the page in a class that overrides `--accent` (see `.theme-ember` in `paper.css`).
`Cite k="a b"` renders a grouped citation, `Cite k="a" prose` renders "Author (year)". `Axiom` takes `kicker` for
premises that are not called axioms, and `Objection` takes a `head` snippet for headings with markup.

Checking the look: headless `chrome --screenshot` catches the cover mid fade-in and cannot go below ~500px wide; use
Playwright (`bun add --no-save playwright`, `chromium.launch({ channel: 'chrome' })`, wait ~2s) for real renders,
including `isMobile` viewports and both `colorScheme`s.

SvelteKit 3 notes: config is passed to `sveltekit()` in `vite.config.ts` (there is no `svelte.config.js`), `$lib` is now
`#lib` (mapped in `package.json` `imports`), and it needs TypeScript 7.1 (currently the `rc` tag). `svelte-check` does
not run on TypeScript 7.1 yet.
