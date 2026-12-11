<script lang="ts">
  import { papers, formatDate } from '#lib/papers.ts';
</script>

<svelte:head>
  <title>Andrew Gazelka</title>
  <meta name="description" content="Andrew Gazelka. Building ix in San Francisco." />
</svelte:head>

<main class="home">
  <header>
    <h1>Andrew Gazelka</h1>
    <p class="muted">Do less, deeply.</p>
    <p>Building <a href="https://ix.dev">ix</a> in San Francisco.</p>
  </header>

  <section>
    <h2>Papers</h2>
    <ul class="papers">
      {#each papers as p (p.slug)}
        <li>
          <a href="/papers/{p.slug}/">
            <span class="title">{p.title}</span>
            <span class="muted">{p.subtitle}</span>
          </a>
          <time class="muted" datetime={p.date}>{formatDate(p.date)}</time>
        </li>
      {/each}
    </ul>
  </section>

  <nav aria-label="Links">
    <a href="https://github.com/andrewgazelka">GitHub</a>
    <a href="https://x.com/andrewgazelka">X</a>
  </nav>
</main>
