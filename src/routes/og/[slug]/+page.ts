import { error } from '@sveltejs/kit';
import { papers } from '#lib/papers.ts';

// Source for the 1200×630 share images: rendered by `bun run og`, never deployed.
export const prerender = false;
export const ssr = false;

export function load({ params }) {
  if (params.slug === 'home') {
    return { slug: 'home', kicker: 'andrewgazelka.github.io', title: 'Andrew Gazelka', subtitle: 'Do less, deeply.', byline: '' };
  }
  const p = papers.find((p) => p.slug === params.slug);
  if (!p) error(404);
  return { slug: p.slug, kicker: 'Paper', title: p.title, subtitle: p.subtitle, byline: p.authors.join(', ') };
}
