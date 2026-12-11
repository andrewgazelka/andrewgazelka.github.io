<script lang="ts">
  import type { Snippet } from 'svelte';
  import H from './H.svelte';
  let { id, n, title, critique, children }: { id: string; n: string; title: string; critique: Snippet; children: Snippet } = $props();
</script>

<section class="objection">
  <H {id} {n} level={3}>{title}</H>
  <div class="critique">
    <span class="runin">Critique.</span>
    {@render critique()}
  </div>
  <div class="reply">
    {@render children()}
  </div>
</section>
