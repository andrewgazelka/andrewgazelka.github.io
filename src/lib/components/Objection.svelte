<script lang="ts">
  import type { Snippet } from 'svelte';
  import H from './H.svelte';
  /** `head`: heading markup, when the plain `title` string is not enough (e.g. code font). */
  let {
    id,
    n,
    title,
    head,
    critique,
    children
  }: { id: string; n: string; title?: string; head?: Snippet; critique: Snippet; children: Snippet } = $props();
</script>

<section class="objection">
  <H {id} {n} level={3}>{#if head}{@render head()}{:else}{title}{/if}</H>
  <div class="critique">
    <span class="runin">Critique.</span>
    {@render critique()}
  </div>
  <div class="reply">
    {@render children()}
  </div>
</section>
