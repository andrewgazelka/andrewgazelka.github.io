import type { Ref } from '#lib/components/ref.ts';

export const refs = {
  benford2019: {
    label: 'Benford 2019',
    authors: 'Benford, James',
    year: 2019,
    title: 'Looking for Lurkers: Co-Orbiters as SETI Observables',
    venue: 'Astrobiology',
    detail: '19 (11): 1379–85'
  },
  blandford1977: {
    label: 'Blandford and Znajek 1977',
    authors: 'Blandford, R. D., and R. L. Znajek',
    year: 1977,
    title: 'Electromagnetic Extraction of Energy from Kerr Black Holes',
    venue: 'Monthly Notices of the Royal Astronomical Society',
    detail: '179 (3): 433–56'
  },
  bostrom2014: {
    label: 'Bostrom 2014',
    authors: 'Bostrom, Nick',
    year: 2014,
    title: 'Superintelligence: Paths, Dangers, Strategies',
    book: true,
    publisher: 'Oxford University Press'
  },
  brin1983: {
    label: 'Brin 1983',
    authors: 'Brin, Glen David',
    year: 1983,
    title: 'The Great Silence: The Controversy Concerning Extraterrestrial Intelligent Life',
    venue: 'Quarterly Journal of the Royal Astronomical Society',
    detail: '24: 283–309'
  },
  hanson2021: {
    label: 'Hanson et al. 2021',
    authors: 'Hanson, Robin, Daniel Martin, Calvin McCarter, and Jonathan Paulson',
    year: 2021,
    title: 'If Loud Aliens Explain Human Earliness',
    venue: 'The Astrophysical Journal',
    detail: '922 (2): 182'
  },
  landauer1961: {
    label: 'Landauer 1961',
    authors: 'Landauer, Rolf',
    year: 1961,
    title: 'Irreversibility and Heat Generation in the Computing Process',
    venue: 'IBM Journal of Research and Development',
    detail: '5 (3): 183–91'
  },
  liu2008: {
    label: 'Liu 2008',
    authors: 'Liu, Cixin',
    year: 2008,
    title: 'The Dark Forest',
    book: true,
    publisher: 'Chongqing Press'
  },
  parfit1984: {
    label: 'Parfit 1984',
    authors: 'Parfit, Derek',
    year: 1984,
    title: 'Reasons and Persons',
    book: true,
    publisher: 'Oxford University Press'
  },
  penrose1969: {
    label: 'Penrose 1969',
    authors: 'Penrose, Roger',
    year: 1969,
    title: 'Gravitational Collapse: The Role of General Relativity',
    venue: 'Rivista Del Nuovo Cimento',
    detail: '1: 252–76'
  },
  sandberg2017: {
    label: 'Sandberg et al. 2017',
    authors: 'Sandberg, Anders, Stuart Armstrong, and Milan M. Ćirković',
    year: 2017,
    title: 'That Is Not Dead Which Can Eternal Lie: The Aestivation Hypothesis for Resolving Fermi’s Paradox',
    venue: 'Journal of the British Interplanetary Society',
    detail: '70: 406–15'
  },
  turner2020: {
    label: 'Turner et al. 2020',
    authors: 'Turner, Alexander Matt, Dylan Hadfield-Menell, and Prasad Tadepalli',
    year: 2020,
    title: 'Conservative Agency via Attainable Utility Preservation',
    venue: 'Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society',
    detail: '385–91'
  },
  wright2015: {
    label: 'Wright et al. 2015',
    authors: 'Wright, Jason T., Roger L. Griffith, Steinn Sigurdsson, Matthew S. Povich, and Brendan Mullan',
    year: 2015,
    title:
      'The Ĝ Infrared Search for Extraterrestrial Civilizations with Large Energy Supplies. III. The Reddest Extended Sources in WISE',
    venue: 'The Astrophysical Journal Supplement Series',
    detail: '219 (2): 19'
  }
} satisfies Record<string, Ref>;

export type RefKey = keyof typeof refs;
