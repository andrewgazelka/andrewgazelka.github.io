export type TocItem = { id: string; n?: string; title: string; sub?: TocItem[] };

export const flatToc = (items: TocItem[]): TocItem[] => items.flatMap((i) => [i, ...(i.sub ?? [])]);
