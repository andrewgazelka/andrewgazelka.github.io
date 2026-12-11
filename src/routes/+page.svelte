<script lang="ts">
  import { papers, formatDate } from '#lib/papers.ts';
  import Nav from '#lib/components/Nav.svelte';
</script>

<svelte:head>
  <title>Andrew Gazelka</title>
  <meta name="description" content="Andrew Gazelka. Building ix in San Francisco." />
</svelte:head>

<Nav />

<main class="home">
  <header>
    <h1>Andrew Gazelka</h1>
    <p class="muted">Do less, deeply.</p>
    <p>Building <a href="https://ix.dev">ix</a> in San Francisco.</p>
  </header>

  <section id="papers">
    <h2>Papers</h2>
    <ul class="papers">
      {#each papers as p (p.slug)}
        <li>
          <a href="/papers/{p.slug}/">
            <span class="title">{p.title}</span>
            <time datetime={p.date}>{formatDate(p.date)}</time>
            <span class="sub">{p.subtitle}</span>
          </a>
        </li>
      {/each}
    </ul>
  </section>
</main>
