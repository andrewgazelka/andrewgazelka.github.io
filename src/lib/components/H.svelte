<script lang="ts">
  import type { Snippet } from 'svelte';
  let { id, n, level = 2, children }: { id: string; n?: string; level?: 2 | 3; children: Snippet } = $props();
</script>

<svelte:element this={`h${level}`} {id} class="h">
  <a class="anchor" href="#{id}" aria-label="Link to this section">§</a>
  {#if n}<span class="n">{n}</span>{/if}<span class="t">{@render children()}</span>
</svelte:element>
