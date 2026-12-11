<script lang="ts">
  import type { TocItem } from './toc.ts';
  let { items, active }: { items: TocItem[]; active: string } = $props();
  const isIn = (i: TocItem) => i.id === active || (i.sub ?? []).some((s) => s.id === active);
</script>

<nav class="toc" aria-label="Contents">
  <div class="toc-label">Contents</div>
  <ol>
    {#each items as i (i.id)}
      <li class:active={i.id === active} class:within={isIn(i)}>
        <a href="#{i.id}">{#if i.n}<span class="n">{i.n}</span>{/if}{i.title}</a>
        {#if i.sub && isIn(i)}
          <ol>
            {#each i.sub as s (s.id)}
              <li class:active={s.id === active}><a href="#{s.id}"><span class="n">{s.n}</span>{s.title}</a></li>
            {/each}
          </ol>
        {/if}
      </li>
    {/each}
  </ol>
</nav>
