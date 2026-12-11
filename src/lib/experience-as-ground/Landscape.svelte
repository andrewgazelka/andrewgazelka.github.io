<script lang="ts">
  /**
   * Figure 1: the two-dimensional landscape of experience. Horizontal: raw hedonic valence.
   * Vertical: depth, attachment and agency. `null` (non-existence) sits outside the plane.
   * HTML rather than SVG so the labels reflow on narrow screens.
   */
  type Item = { text: string; strong?: string; size: number; x: number };
  // Order is top to bottom within each quadrant; x is the horizontal offset in the source figure.
  const quads: { cls: string; label: string; items: Item[] }[] = [
    { cls: 'tl', label: 'Aching and high-dimensional', items: [
      { strong: 'Longing', text: ' & love-tethered grief', size: 2.3, x: 2 },
      { text: 'Hard craft & blood-red stakes', size: 2, x: 18 },
      { text: 'Benign masochism & surrender', size: 2, x: 0 }
    ] },
    { cls: 'tr', label: 'Warm and high-dimensional', items: [
      { strong: 'Mutual love', text: ' & secure belonging', size: 2.8, x: 14 },
      { text: 'Flow, mastery & awe', size: 2.2, x: 8 },
      { text: 'Play, warmth & curiosity', size: 2, x: 0 }
    ] },
    { cls: 'bl', label: 'Painful and collapsed', items: [
      { text: 'Corrosive guilt & dread', size: 2, x: 25 },
      { text: 'Unchosen humiliation & decay', size: 2.3, x: 7 },
      { strong: 'Abandonment', text: ' & pointless torture', size: 2.8, x: 0 }
    ] },
    { cls: 'br', label: 'Pleasant and collapsed', items: [
      { text: 'Fantasy substitution & proxies', size: 2, x: 0 },
      { text: 'Empty scrolling & flat buzz', size: 2.2, x: 10 },
      { text: 'Crashing neurotoxic craving', size: 2.5, x: 20 }
    ] }
  ];
</script>

<div class="landscape">
  <div class="ls-plane-wrap">
    <div class="ls-pole top"><strong>High-dimensional / admirable</strong> <em>(attachment, agency & coherence)</em></div>
    <div class="ls-plane">
      <span class="ls-axis-label left">Ache / pain (−)</span>
      <span class="ls-axis-label right">Pleasure / warmth (+)</span>
      {#each quads as q (q.cls)}
        <ul class="ls-q {q.cls}" aria-label={q.label}>
          {#each q.items as it (it.text)}
            <li style:--x="{it.x}px">
              <span class="dot" style:--d="{it.size * 3.4}px"></span>
              <span>{#if it.strong}<strong>{it.strong}</strong>{/if}{it.text}</span>
            </li>
          {/each}
        </ul>
      {/each}
    </div>
    <div class="ls-pole bottom"><strong>Collapsed / shattering</strong> <em>(severed attachment & loss of agency)</em></div>
  </div>
  <div class="ls-null">
    <code>null</code>
    <strong>Outside all axes</strong>
    <span>Non-existence (unborn or dreamless exit). Not 0 or −1: no subject, no axis. <em>To want, you must exist.</em></span>
  </div>
</div>

<style>
  .landscape {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.1rem;
    font-size: 0.76rem;
    line-height: 1.35;
    font-variant-numeric: lining-nums;
  }
  @media (min-width: 760px) {
    .landscape { grid-template-columns: 1fr 11.5rem; align-items: center; }
  }
  .ls-pole {
    text-align: center;
    color: var(--muted);
    padding: 0.3rem 0;
  }
  .ls-pole strong { color: var(--fg); font-weight: 650; }
  .ls-plane {
    position: relative;
    display: grid;
    grid-template-columns: 1fr 1fr;
    border: 1px dotted var(--rule-strong);
    border-radius: 10px;
    overflow: hidden;
  }
  /* The two axes, with arrowheads. */
  .ls-plane::before,
  .ls-plane::after {
    content: '';
    position: absolute;
    background: var(--fg);
    pointer-events: none;
  }
  .ls-plane::before { left: 0; right: 0; top: 50%; height: 1px; }
  .ls-plane::after { top: 0; bottom: 0; left: 50%; width: 1px; }
  .ls-axis-label {
    position: absolute;
    top: 50%;
    transform: translateY(-115%);
    z-index: 1;
    font-style: italic;
    font-size: 0.92em;
    color: var(--muted);
  }
  .ls-axis-label.left { left: 0.55rem; }
  .ls-axis-label.right { right: 0.55rem; }
  .ls-q {
    list-style: none;
    margin: 0;
    padding: 0.95rem 0.8rem 1.35rem 0.9rem;
    display: grid;
    gap: 0.55rem;
    align-content: start;
  }
  .ls-q.tl, .ls-q.tr { background: color-mix(in oklab, var(--accent) 5%, transparent); }
  .ls-q.bl, .ls-q.br { padding-top: 1.6rem; padding-bottom: 0.95rem; align-content: end; }
  .ls-q li {
    display: flex;
    align-items: baseline;
    gap: 0.5rem;
    padding-left: var(--x);
  }
  .dot {
    flex: none;
    width: var(--d);
    height: var(--d);
    border-radius: 50%;
    background: var(--fg);
    transform: translateY(-0.05em);
  }
  .ls-q.tr .dot, .ls-q.tl .dot { background: var(--accent); }
  .ls-q.bl .dot, .ls-q.br .dot { background: transparent; box-shadow: inset 0 0 0 1.2px var(--fg); }
  .ls-q strong { font-weight: 650; }
  .ls-null {
    display: grid;
    gap: 0.3rem;
    justify-items: center;
    text-align: center;
    padding: 1rem 0.9rem;
    border: 1px dashed var(--muted);
    border-radius: 10px;
    color: var(--muted);
  }
  .ls-null code { font-size: 1.1em; color: var(--fg); }
  .ls-null strong { color: var(--fg); font-weight: 650; }
  @media (max-width: 520px) {
    .landscape { font-size: 0.7rem; }
    .ls-q { padding-left: 0.55rem; padding-right: 0.45rem; }
    .ls-q li { padding-left: calc(var(--x) * 0.4); }
  }
</style>
