export type Paper = {
  slug: string;
  title: string;
  subtitle: string;
  authors: string[];
  date: string; // YYYY-MM
};

/** Newest first. Each slug has a page at src/routes/papers/<slug>/. */
export const papers: Paper[] = [
  {
    slug: 'experience-as-ground',
    title: 'Experience as Ground',
    subtitle: 'An Interdisciplinary Synthesis of Philosophy, Neuroscience, Evolutionary Biology, and Psychology on What Matters',
    authors: ['Andrew Gazelka'],
    date: '2026-12'
  },
  {
    slug: 'silent-equilibrium',
    title: 'The Silent Equilibrium',
    subtitle: 'Physical Law, Reversible Agency, and the Observable Structure of Mature Intelligence',
    authors: ['Andrew Gazelka'],
    date: '2026-12'
  }
];

export function formatDate(ym: string): string {
  const [y, m] = ym.split('-').map(Number);
  return new Date(y, m - 1).toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
}
