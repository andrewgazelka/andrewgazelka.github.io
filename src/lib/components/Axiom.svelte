<script lang="ts">
  import type { Snippet } from 'svelte';
  /** A premise card. `n` is the watermark; `kicker` defaults to "Axiom n". */
  let { id, n, title, kicker, children }: { id: string; n: number | string; title: string; kicker?: string; children: Snippet } = $props();
</script>

<section {id} class="axiom stmt">
  <div class="axiom-n" aria-hidden="true">{n}</div>
  <div class="kicker">{kicker ?? `Axiom ${n}`}</div>
  <h3 class="stmt-title">{title}</h3>
  <p>{@render children()}</p>
</section>
