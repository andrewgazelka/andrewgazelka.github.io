<script lang="ts">
  import { getContext } from 'svelte';
  import RefText from './RefText.svelte';
  import { REFS_CONTEXT, type Ref } from './ref.ts';

  /**
   * `k`: one key, or several separated by spaces: "(Hobbes 1651; Axelrod 1984)".
   * `year`: "(1969)", where the author is already in the sentence.
   * `prose`: "Hamilton (1964)", the author named by the citation itself.
   */
  let { k, year = false, prose = false }: { k: string; year?: boolean; prose?: boolean } = $props();
  const all = getContext<Record<string, Ref>>(REFS_CONTEXT);
  const items = $derived.by(() =>
    k.split(/\s+/).map((key) => {
      const r = all[key];
      if (!r) throw new Error(`Unknown reference: ${key}`);
      return { key, r };
    })
  );
  const author = (r: Ref) => r.label.replace(/ \d{4}$/, '');
</script>

{#snippet item(key: string, r: Ref, text: string | number)}<span class="cite-item"><a href="#ref-{key}">{text}</a><span class="cite-card" role="tooltip"><RefText {r} /></span></span>{/snippet}

<span class="cite">{#if prose}{author(items[0].r)}&nbsp;({@render item(items[0].key, items[0].r, items[0].r.year)}){:else}({#each items as { key, r }, i (key)}{#if i > 0}{'; '}{/if}{@render item(key, r, year ? r.year : r.label)}{/each}){/if}</span>
