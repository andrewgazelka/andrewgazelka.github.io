<script lang="ts">
  import { papers, formatDate } from '#lib/papers.ts';
  import Nav from '#lib/components/Nav.svelte';
  import Meta from '#lib/components/Meta.svelte';
</script>

<Meta
  title="Andrew Gazelka"
  description="Andrew Gazelka. Do less, deeply. Building ix in San Francisco. Papers."
  path="/"
  image="/og/home.jpg"
  imageAlt="Andrew Gazelka, over a rendered black hole lensing a starfield."
/>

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
