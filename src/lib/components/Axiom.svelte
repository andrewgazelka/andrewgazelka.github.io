<script lang="ts">
  import type { Snippet } from 'svelte';
  let { id, n, title, children }: { id: string; n: number; title: string; children: Snippet } = $props();
</script>

<section {id} class="axiom stmt">
  <div class="axiom-n" aria-hidden="true">{n}</div>
  <div class="kicker">Axiom {n}</div>
  <h3 class="stmt-title">{title}</h3>
  <p>{@render children()}</p>
</section>
