<script lang="ts">
  import { getContext } from 'svelte';
  import RefText from './RefText.svelte';
  import { REFS_CONTEXT, type Ref } from './ref.ts';

  /** `year`: narrative form, "Penrose (1969)", where the author is already in the sentence. */
  let { k, year = false }: { k: string; year?: boolean } = $props();
  const all = getContext<Record<string, Ref>>(REFS_CONTEXT);
  const r = $derived.by(() => {
    const ref = all[k];
    if (!ref) throw new Error(`Unknown reference: ${k}`);
    return ref;
  });
</script>

<span class="cite">(<a href="#ref-{k}">{year ? r.year : r.label}</a>)<span class="cite-card" role="tooltip"><RefText {r} /></span></span>
