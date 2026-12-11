<script lang="ts">
  /** Six concentric rings of care (0 = the relay self at the centre); the given ring is marked. */
  let { ring }: { ring: number } = $props();
  const R = [2.6, 5, 7.2, 9.4, 11.6, 13.8];
</script>

<svg class="ring-glyph" viewBox="-15 -15 30 30" width="30" height="30" aria-hidden="true">
  {#each R as r, i (i)}
    {#if i === 0}
      <circle {r} class:on={ring === 0} class="core" />
    {:else}
      <circle {r} class:on={ring === i} class="ring" />
    {/if}
  {/each}
</svg>

<style>
  .ring-glyph { flex: none; overflow: visible; }
  .ring { fill: none; stroke: var(--rule-strong); stroke-width: 0.9; }
  .core { fill: var(--rule-strong); }
  .ring.on { stroke: var(--accent); stroke-width: 2.1; }
  .core.on { fill: var(--accent); }
</style>
