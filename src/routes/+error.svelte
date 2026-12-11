<script lang="ts">
  import { page } from '$app/state';
  import Nav from '#lib/components/Nav.svelte';
</script>

<svelte:head><title>{page.status} · Andrew Gazelka</title></svelte:head>

<Nav />

<main class="home">
  <h1>{page.status === 404 ? 'Not found' : 'Error'}</h1>
  <p class="muted">Nothing lives here.</p>
  <nav><a href="/">Andrew Gazelka</a></nav>
</main>
