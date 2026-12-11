<script lang="ts">
  import type { Snippet } from 'svelte';
  let { id, n, title, claim, children }: { id: string; n: number; title: string; claim: Snippet; children: Snippet } = $props();
</script>

<section {id} class="prop stmt">
  <div class="kicker"><a href="#{id}">Proposition {n}</a></div>
  <h3 class="stmt-title">{title}</h3>
  <p class="claim">{@render claim()}</p>
  <div class="argument">
    {@render children()}
  </div>
</section>
