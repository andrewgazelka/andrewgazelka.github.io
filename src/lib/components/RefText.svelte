<script lang="ts">
  import type { Ref } from './ref.ts';
  let { r }: { r: Ref } = $props();
</script>

{r.authors}{r.authors.endsWith(".") ? "" : "."} {r.year}. {#if r.book}<i>{r.title}</i>. {r.publisher}.{:else}“{r.title}.” <i>{r.venue}</i>{#if r.detail}&nbsp;{r.detail}{/if}.{/if}
