/** One bibliography entry (author–date style). */
export type Ref = {
  /** Author–year label as it appears in running text, e.g. "Turner et al. 2020". */
  label: string;
  authors: string;
  year: number;
  title: string;
  /** A book: title in italics, no quotes. */
  book?: boolean;
  /** Journal or proceedings, in italics after an article title. */
  venue?: string;
  /** Volume, issue, pages. */
  detail?: string;
  publisher?: string;
};

export const REFS_CONTEXT = 'paper-refs';
