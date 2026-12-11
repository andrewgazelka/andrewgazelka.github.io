<script lang="ts">
  /**
   * Logical structure of the paper. Edges follow the text exactly: each proposition
   * links to the axioms its statement or argument names (Prop 1 "under Axiom 1", for the
   * aligned regime of Axiom 4(a); Prop 2 "By Axiom 2", for the competitive regime 4(b);
   * Prop 3 "By Axiom 2"; Prop 4 "By Axiom 3"), and the theorem combines all four.
   */
  type Node = { id: string; href: string; kicker: string; name: string; col: 0 | 1 | 2; row: number };

  const nodes: Node[] = [
    { id: 'A1', href: '#axiom-1', kicker: 'Axiom 1', name: 'Relativistic locality', col: 0, row: 0 },
    { id: 'A2', href: '#axiom-2', kicker: 'Axiom 2', name: 'Cost of computation', col: 0, row: 1 },
    { id: 'A3', href: '#axiom-3', kicker: 'Axiom 3', name: 'Mass–energy hierarchy', col: 0, row: 2 },
    { id: 'A4', href: '#axiom-4', kicker: 'Axiom 4', name: 'Aligned vs. competitive', col: 0, row: 3 },
    { id: 'P1', href: '#prop-1', kicker: 'Proposition 1', name: 'Aligned minds go dark', col: 1, row: 0 },
    { id: 'P2', href: '#prop-2', kicker: 'Proposition 2', name: 'Predators stay hidden', col: 1, row: 1 },
    { id: 'P3', href: '#prop-3', kicker: 'Proposition 3', name: 'Bank mass, compute cold', col: 1, row: 2 },
    { id: 'P4', href: '#prop-4', kicker: 'Proposition 4', name: 'Black holes over stars', col: 1, row: 3 },
    { id: 'T', href: '#theorem', kicker: 'Theorem', name: 'The Silent Equilibrium', col: 2, row: 1.5 }
  ];

  const edges: { from: string; to: string; note?: string }[] = [
    { from: 'A1', to: 'P1' },
    { from: 'A4', to: 'P1', note: 'a' },
    { from: 'A2', to: 'P2' },
    { from: 'A4', to: 'P2', note: 'b' },
    { from: 'A2', to: 'P3' },
    { from: 'A3', to: 'P4' },
    { from: 'P1', to: 'T' },
    { from: 'P2', to: 'T' },
    { from: 'P3', to: 'T' },
    { from: 'P4', to: 'T' }
  ];

  const W = 176, H = 50, GAP = 14, COLX = [0, 262, 524];
  const byId = Object.fromEntries(nodes.map((n) => [n.id, n]));
  const x = (n: Node) => COLX[n.col];
  const y = (n: Node) => n.row * (H + GAP);
  const width = COLX[2] + W;
  const height = 3 * (H + GAP) + H;

  function path(e: { from: string; to: string }) {
    const a = byId[e.from], b = byId[e.to];
    const x1 = x(a) + W, y1 = y(a) + H / 2, x2 = x(b) - 6, y2 = y(b) + H / 2;
    const mx = (x1 + x2) / 2;
    return `M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`;
  }

  let hover = $state<string | null>(null);

  // Everything upstream and downstream of the hovered node.
  const related = $derived.by(() => {
    if (!hover) return null;
    const set = new Set([hover]);
    const walk = (id: string, dir: 'up' | 'down') => {
      for (const e of edges) {
        const [here, next] = dir === 'down' ? [e.from, e.to] : [e.to, e.from];
        if (here === id && !set.has(next)) {
          set.add(next);
          walk(next, dir);
        }
      }
    };
    walk(hover, 'up');
    walk(hover, 'down');
    return set;
  });
  const on = (id: string) => !related || related.has(id);
  const edgeOn = (e: { from: string; to: string }) => !related || (related.has(e.from) && related.has(e.to));
</script>

<div class="map" role="group" aria-label="How the axioms and propositions combine into the theorem">
  <svg viewBox="-1 -1 {width + 2} {height + 2}" width={width + 2} height={height + 2}>
    <defs>
      <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,1 L9,5 L0,9" fill="none" stroke="context-stroke" stroke-width="1.6" />
      </marker>
    </defs>

    {#each edges as e (e.from + e.to)}
      <path class="edge" class:dim={!edgeOn(e)} class:hot={related && edgeOn(e)} d={path(e)} marker-end="url(#arrow)" />
    {/each}

    {#each edges.filter((e) => e.note) as e (e.from + e.to + 'n')}
      {@const a = byId[e.from]}
      <text class="note" class:dim={!edgeOn(e)} x={x(a) + W + 10} y={y(a) + H / 2 + (e.note === 'a' ? -9 : 14)}>({e.note})</text>
    {/each}

    {#each nodes as n (n.id)}
      <a
        href={n.href}
        class="node"
        class:dim={!on(n.id)}
        class:theorem={n.id === 'T'}
        onpointerenter={() => (hover = n.id)}
        onpointerleave={() => (hover = null)}
        onfocus={() => (hover = n.id)}
        onblur={() => (hover = null)}
      >
        <rect x={x(n)} y={y(n)} width={W} height={H} rx="8" />
        <text x={x(n) + 14} y={y(n) + 20} class="kicker">{n.kicker}</text>
        <text x={x(n) + 14} y={y(n) + 38} class="name">{n.name}</text>
      </a>
    {/each}
  </svg>
</div>

<style>
  .map {
    overflow-x: auto;
    padding: 0.25rem 0;
  }
  svg {
    display: block;
    margin: 0 auto;
    max-width: 100%;
    height: auto;
    min-width: 560px;
    font-family: var(--font);
  }
  .edge {
    fill: none;
    stroke: var(--rule-strong);
    stroke-width: 1.25;
    transition: stroke 160ms ease, opacity 160ms ease;
  }
  .edge.hot {
    stroke: var(--accent);
    stroke-width: 1.6;
  }
  .note {
    font-size: 12px;
    font-style: italic;
    fill: var(--muted);
  }
  rect {
    fill: var(--bg);
    stroke: var(--rule-strong);
    stroke-width: 1;
    transition: stroke 160ms ease, fill 160ms ease;
  }
  .kicker {
    font-size: 10.5px;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    fill: var(--muted);
    font-variant-numeric: lining-nums;
  }
  .name {
    font-size: 14.5px;
    font-weight: 560;
    fill: var(--fg);
  }
  .node {
    cursor: pointer;
    text-decoration: none;
    outline: none;
  }
  .node:hover rect,
  .node:focus-visible rect {
    stroke: var(--accent);
  }
  .theorem rect {
    fill: var(--fg);
    stroke: var(--fg);
  }
  .theorem .name {
    fill: var(--bg);
  }
  .theorem .kicker {
    fill: color-mix(in oklab, var(--bg) 65%, var(--fg));
  }
  .dim {
    opacity: 0.22;
  }
  .node,
  .note {
    transition: opacity 160ms ease;
  }
</style>
